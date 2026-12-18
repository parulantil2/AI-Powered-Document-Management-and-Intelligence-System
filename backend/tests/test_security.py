
import jwt

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)

from app.core.config import settings


# TEST 1: Password hashing
def test_password_hashing():

    password = "StrongPassword123!"

    hashed = hash_password(password)

    assert hashed != password

    assert hashed.startswith("$argon2id$")


# TEST 2: Correct password verification
def test_correct_password():

    password = "StrongPassword123!"

    hashed = hash_password(password)

    assert verify_password(password, hashed) is True


# TEST 3: Incorrect password verification
def test_wrong_password():

    hashed = hash_password("StrongPassword123!")

    assert verify_password("WrongPassword123!", hashed) is False


# TEST 4: JWT generation
def test_token_generation():

    token = create_access_token(1)

    assert isinstance(token, str)

    assert len(token) > 20


# TEST 5: JWT verification
def test_token_verification():

    token = create_access_token(10)

    payload = decode_access_token(token)

    assert payload["sub"] == "10"


# TEST 6: Invalid JWT
def test_invalid_token():

    try:

        decode_access_token("invalid.token.value")

    except jwt.InvalidTokenError:

        assert True

    else:

        assert False, "Invalid token was accepted"
