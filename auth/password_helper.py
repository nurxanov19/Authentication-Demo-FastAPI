from pwdlib import PasswordHash


password_hash = PasswordHash.recommended()   # Create a PasswordHash instance with recommended settings - it will be used for hashing and verifying passwords.

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def get_password_hash(password):
    return password_hash.hash(password)

