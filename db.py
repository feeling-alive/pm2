import psycopg2
from datetime import datetime, timedelta
from models.user import User
from psycopg2 import sql

DB_CONFIG = {
    'dbname': 'uk_manager',
    'user': 'postgres',
    'password': '123123',
    'host': 'localhost',
    'port': '5432'
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def get_user_by_login(login: str) -> User | None:
    """
    Возвращает объект User по логину или None.
    """
    query = sql.SQL("""
        SELECT user_id, login, password, role, last_login, blocked, first_login, failed_attempts
        FROM "User"
        WHERE login = %s
    """)
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (login,))
            row = cur.fetchone()
            if row:
                return User(*row)
    return None

def update_last_login(user_id: int, time: datetime) -> None:
    """
    Обновляет время последней авторизации и сбрасывает failed_attempts.
    """
    query = sql.SQL("""
        UPDATE "User"
        SET last_login = %s,
            failed_attempts = 0
        WHERE user_id = %s
    """)
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (time, user_id))
            conn.commit()

def block_user(user_id: int) -> None:
    """
    Устанавливает блокировку пользователя.
    """
    query = sql.SQL("""
        UPDATE "User"
        SET blocked = TRUE
        WHERE user_id = %s
    """)
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (user_id,))
            conn.commit()

def increment_failed_attempts(user_id: int) -> int:
    """
    Увеличивает счётчик неудачных попыток и возвращает новое значение.
    """
    select_q = sql.SQL("SELECT failed_attempts FROM \"User\" WHERE user_id = %s")
    update_q = sql.SQL("""
        UPDATE "User"
        SET failed_attempts = failed_attempts + 1
        WHERE user_id = %s
        RETURNING failed_attempts
    """)
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(update_q, (user_id,))
            new_count = cur.fetchone()[0]
            conn.commit()
            return new_count

def verify_current_password(user_id: int, current_password: str) -> bool:
    """
    Проверяет правильность текущего пароля.
    """
    query = sql.SQL("SELECT password FROM \"User\" WHERE user_id = %s")
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (user_id,))
            stored = cur.fetchone()
            if stored and stored[0] == current_password:
                return True
    return False

def change_password(user_id: int, new_pass: str) -> None:
    """
    Меняет пароль, сбрасывает first_login и failed_attempts.
    """
    query = sql.SQL("""
        UPDATE "User"
        SET password = %s,
            first_login = FALSE,
            failed_attempts = 0
        WHERE user_id = %s
    """)
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, (new_pass, user_id))
            conn.commit()

def check_and_block_inactive(user: User) -> bool:
    """
    Блокирует пользователя, если не было входа >30 дней.
    Возвращает True, если пользователь заблокирован.
    """
    if user.last_login and (datetime.now() - user.last_login) > timedelta(days=30):
        block_user(user.user_id)
        return True
    return False

def get_all_users() -> list[User]:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT user_id, login, password, role, last_login,
                   blocked, first_login, failed_attempts
            FROM "User"
            ORDER BY user_id
        """)
        return [User(*row) for row in cur.fetchall()]

def create_user(login: str, role: str, password: str) -> bool:
    with get_connection() as conn, conn.cursor() as cur:
        try:
            cur.execute("""
                INSERT INTO "User"(login, password, role)
                VALUES (%s,%s,%s)
            """, (login, password, role))
            conn.commit()
            return True
        except psycopg2.errors.UniqueViolation:
            return False

def update_user(user_id: int, login: str, role: str) -> None:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("""
            UPDATE "User"
            SET login=%s, role=%s
            WHERE user_id=%s
        """, (login, role, user_id))
        conn.commit()

def toggle_block(user_id: int, block: bool) -> None:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("""
            UPDATE "User"
            SET blocked=%s, failed_attempts=0
            WHERE user_id=%s
        """, (block, user_id))
        conn.commit()

def get_all_users() -> list[User]:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT user_id, login, password, role,
                   last_login, blocked, first_login, failed_attempts
            FROM "User"
            ORDER BY user_id
        """)
        return [User(*row) for row in cur.fetchall()]

def create_user(login: str, role: str, password: str) -> bool:
    with get_connection() as conn, conn.cursor() as cur:
        try:
            cur.execute("""
                INSERT INTO "User"(login, password, role)
                VALUES (%s, %s, %s)
            """, (login, password, role))
            conn.commit()
            return True
        except psycopg2.errors.UniqueViolation:
            conn.rollback()
            return False

def update_user(user_id: int, login: str, role: str) -> None:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("""
            UPDATE "User"
            SET login = %s, role = %s
            WHERE user_id = %s
        """, (login, role, user_id))
        conn.commit()

def toggle_block(user_id: int, block: bool) -> None:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("""
            UPDATE "User"
            SET blocked = %s, failed_attempts = 0
            WHERE user_id = %s
        """, (block, user_id))
        conn.commit()

def get_user_apartments(user_login: str) -> list[tuple]:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT apartment_id, building_id, apartment_number
            FROM public.apartment
            WHERE owner_name = %s
            ORDER BY apartment_id
        """, (user_login,))
        return cur.fetchall()


def get_user_payments(user_login: str) -> list[tuple]:
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT p.payment_id,
                   p.apartment_id,
                   p.period,
                   p.charged,
                   p.paid
            FROM public.payment AS p
            JOIN public.apartment AS a
              ON p.apartment_id = a.apartment_id
            WHERE a.owner_name = %s
            ORDER BY p.payment_id DESC
        """, (user_login,))
        return cur.fetchall()


