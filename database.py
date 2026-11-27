import sqlite3
import hashlib
from pathlib import Path
from werkzeug.security import generate_password_hash, check_password_hash
import hmac

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "unidin.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def verifica_senha_legado(stored_hash):
    return not (stored_hash or "").startswith("scrypt:")

def encripta_password(password):
    return generate_password_hash(password, method="scrypt")

def verifica_password(hash, password):
    if not hash:
        return False

    if not verifica_senha_legado(hash):
        return check_password_hash(hash, password)
    
    legado = hashlib.sha512(password.encode("utf-8")).hexdigest()
    return hmac.compare_digest(legado, hash)

def init_db():
    conn = get_connection()
    '''
        Essa função está intencionalmente 'vazia' para que você, caro(a) aluno(a), não veja o formato completo das tabelas, bem como ela está populada :)
    '''
    
    conn.close()
