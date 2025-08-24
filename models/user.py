from hashlib import sha256

from pydantic import BaseModel, Field, field_validator

from common.crypt import hash_password


class UserModel(BaseModel):
    username: str
    password_hash: str = Field(default=hash_password("p@ssw0rd"))
    age: int = Field(default=0, gt=0, lt=150)  # age 必须在 0-150 之间
    friends: list[int] = Field(default_factory=list)  # 好友列表，默认空列表

    @field_validator("username")
    def username_must_alpha(cls, v: str):
        if not v.isalpha():
            raise ValueError("Username must contain only alphabetic characters")
        return v


class UserEntity(UserModel):
    id: int


# class AddUserModel(BaseModel):
#     name: str


# class UpdateUserModel(BaseModel):
#     name: str
