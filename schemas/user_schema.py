from pydantic import BaseModel, model_validator
from typing import List
class UserLoginSchema(BaseModel):
    username: str
    password: str


class UserRegisterSchema(UserLoginSchema):
    confirm_password: str

    @model_validator(mode="before")
    def validate_password(self):
        if self["password"] != self["confirm_password"]:
            raise ValueError("password don't match")
        return self


class UserSchema(BaseModel):
    id: int
    username: str
    fullname: str = "Akmal Razokov"



class RoleCreateSchema(BaseModel):
    name: str
    permissions: List[int]