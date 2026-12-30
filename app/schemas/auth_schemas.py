from pydantic import BaseModel, field_validator


class PasswordValidateSchema(BaseModel):
    password: str

    @field_validator("password")
    @classmethod
    def password_validate(cls, value) -> str:
        if len(value) < 8:
            raise ValueError(
                "Password must contains at least 8 symbols"
            )
        if not any(v.isdigit() for v in value):
            raise ValueError(
                "Password must contains at least 1 digit"
            )
        if not any(v.isupper() for v in value):
            raise ValueError(
                "Password must contains at least 1 upper letter"
            )
        if not any(v in "!@#$%^&*/" for v in value):
            raise ValueError(
                "Password must contains at least 1 special character"
            )

        return value

class UserRegisterSchema(PasswordValidateSchema):
    email: str

class AccessTokenSchema(BaseModel):
    access_token: str


class RefreshTokenSchema(BaseModel):
    refresh_token: str


class TokenPairSchemaResponse(AccessTokenSchema, RefreshTokenSchema):
    token_type: str = "bearer"