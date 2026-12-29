from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

DUMMY_PASSWORD = "my-secret-password123!@#"

def hash_password(password: str) -> str:
    return password_hash.hash(password=password)

def validate_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password=password, hash=hashed_password)