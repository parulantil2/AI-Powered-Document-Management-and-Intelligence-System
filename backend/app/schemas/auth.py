
from pydantic import BaseModel, EmailStr, Field, ConfigDict


# Registration request
class UserRegister(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    password: str = Field(
        min_length=12,
        max_length=128
    )


# Login request
class UserLogin(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=1,
        max_length=128
    )


# Public user response
class UserResponse(BaseModel):

    id: int

    name: str

    email: EmailStr

    is_active: bool

    role_id: int

    model_config = ConfigDict(from_attributes=True)


# Token response
class TokenResponse(BaseModel):

    access_token: str

    token_type: str = "bearer"
