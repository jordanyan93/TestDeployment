from passlib.context import CryptContext

## Tells passlib we want to use bcrypt to hash passwords. The deprecated="auto" argument tells passlib to automatically handle any deprecated hashing algorithms.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)