from os import path
from typing import Optional

from fastapi import APIRouter, File, Form, UploadFile

from common import first
from common.crypt import hash_password
from models import UserEntity, UserModel

user = APIRouter()


users_data: list[UserEntity] = [
    UserEntity(id=1, username="Alice"),
    UserEntity(id=2, username="Bob"),
    UserEntity(id=3, username="Charlie"),
]


@user.get("/")
def get_all_users(
    kw: Optional[str] = None,
):  # query 参数， 使用 Optional[str] 做类型声明
    result = users_data
    if kw:
        result = list(filter(lambda u: kw.lower() in u.username.lower(), result))

    return {"code": 0, "data": result}


@user.get("/{user_id}")  # path 参数
def get_user(user_id: int):  # 使用 user_id: int 做类型声明
    # 第一种写法
    # user = next((u for u in users_data if u.id == user_id), None)

    # 第二种写法：filter
    # user = next(filter(lambda u: u.id == user_id, users_data))

    user = first(users_data, lambda u: u.id == user_id)

    if user:
        return {"code": 0, "data": user}
    return {"code": 1, "error": "User not found"}


@user.post("/")
def add_user(user: UserModel):
    new_user_id = max(u.id for u in users_data) + 1
    new_user = UserEntity(id=new_user_id, username=user.username, friends=user.friends)
    users_data.append(new_user)
    return {"code": 0, "data": new_user}


@user.put("/{user_id}")
def update_user(user_id: int, user: UserModel):
    user_item = first(users_data, lambda u: u.id == user_id)
    if user_item:
        user_item.username = user.username  # 更新用户的名称
        user_item.friends = user.friends  # 更新用户的好友列表
        return {"code": 0, "data": user_item}
    return {"code": 1, "error": "User not found"}


@user.delete("/{user_id}")
def delete_user(user_id: int):
    user_item = first(users_data, lambda u: u.id == user_id)
    if user_item:
        users_data.remove(user_item)
        return {"code": 0, "data": user_item}
    return {"code": 1, "error": "User not found"}


@user.post("/sign-in")
def sign_in(username: str = Form(), password: str = Form()):
    user_item = first(
        users_data,
        lambda u: u.username == username and u.password_hash == hash_password(password),
    )
    if user_item:
        return {"code": 0, "data": user_item}
    return {"code": 1, "error": "Invalid username or password"}


@user.post("/{user_id}/set-avatar")
def set_avatar(user_id: int, avatar: bytes = File()):
    user_item = first(users_data, lambda u: u.id == user_id)
    if user_item:
        # 在这里处理上传的头像文件
        # 例如，将头像保存到服务器或数据库
        avatar_path = path.join(f"avatars/{user_id}.png")
        with open(avatar_path, "wb") as f:
            f.write(avatar)
        return {"code": 0, "data": {"user_id": user_id, "avatar_path": avatar_path}}
    return {"code": 1, "error": "User not found"}


@user.post("/{user_id}/set-avatar-v2")
def set_avatar_v2(user_id: int, avatar: UploadFile):
    print(f"Received avatar {avatar.filename} for user: {user_id}")

    user_item = first(users_data, lambda u: u.id == user_id)
    if user_item:
        # 在这里处理上传的头像文件
        # 例如，将头像保存到服务器或数据库
        avatar_path = path.join(f"avatars/{user_id}.png")
        with open(avatar_path, "wb") as f:
            for line in avatar.file:
                f.write(line)
        return {"code": 0, "data": {"user_id": user_id, "avatar_path": avatar_path}}
    return {"code": 1, "error": "User not found"}
