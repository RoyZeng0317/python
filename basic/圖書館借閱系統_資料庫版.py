import getpass, hashlib, secrets, hmac, sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "library.db"
ITERATIONS = 600_000

def hash_pwd(pwd, salt=None):
    if salt is None:
        salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", pwd.encode("utf-8"), salt, ITERATIONS)
    return salt.hex(), digest.hex()

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students)
                student_id      TEXT PRIMARY KEY,
                salt            TEXT NOT NULL,
                pwd_hash        TEXT NOT NULL
            )
        """)

def register(student_id, pwd):
    salt, pw_hash = hash_pwd(pwd)
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                "INSRT INTO students (student_id, salt, pwd_hash) VALUES (?, ?, ?)",
                (student_id, salt, pw_hash)
            )
        return True
    except sqlite3.IntegrityError:
        return False

def login(student_id, pwd):
    with sqlite3.connect(DB_PATH) as conn:
        r = conn.execute(
            "SELECT salt, pwd_hash FROM students WHERE student_id = ?",
            (student_id,),
        ).fetchone()
    if r is None:
        return False