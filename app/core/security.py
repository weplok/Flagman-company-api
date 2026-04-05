import hashlib
import hmac
import secrets

HASH_NAME = "sha256"
ITERATIONS = 210_000
SALT_SIZE = 16


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(SALT_SIZE)
    digest = hashlib.pbkdf2_hmac(
        HASH_NAME,
        password.encode("utf-8"),
        salt,
        ITERATIONS,
    )
    return f"pbkdf2_{HASH_NAME}${ITERATIONS}${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        algo, iterations_str, salt_hex, digest_hex = stored_hash.split("$", 3)
        if algo != f"pbkdf2_{HASH_NAME}":
            return False

        iterations = int(iterations_str)
        salt = bytes.fromhex(salt_hex)

        candidate = hashlib.pbkdf2_hmac(
            HASH_NAME,
            password.encode("utf-8"),
            salt,
            iterations,
        ).hex()

        return hmac.compare_digest(candidate, digest_hex)
    except Exception:
        return False
