from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from models.models import User, BlackListedToken, Role, Permission
from schemas.user_schema import UserSchema, UserRegisterSchema, UserLoginSchema, RoleCreateSchema
from helpers.utils import is_authenticated, hash_password, verify_password, generate_token, JWTBearer
from permissions import has_permission
user_route = APIRouter()

@user_route.post("/register", status_code=status.HTTP_201_CREATED)
async def user_register(user_data: UserRegisterSchema, db: Session = Depends(get_db)):
    is_user = is_authenticated(user_data.username)
    if is_user:
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
    hashed_pass = hash_password(user_data.password)
    new_user = User(username=user_data.username, password=hashed_pass)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@user_route.post("/login", status_code=status.HTTP_200_OK)
async def user_login(user_data:UserLoginSchema, db:Session=Depends(get_db)):
    user = is_authenticated(user_data.username)
    if not user or not verify_password(user_data.password, user.password):
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="invalid credentials")
    return generate_token(user.id)


@user_route.post("/logout", dependencies=[Depends(JWTBearer())], status_code=status.HTTP_200_OK)
async def user_logout(token:str, db:Session = Depends(get_db)):
    blocked = BlackListedToken(token = token)
    db.add(blocked)
    db.commit()
    return {"message":"Successfully logged out"}



@user_route.post("/add-role-to-user", status_code=status.HTTP_200_OK)
async def add_role_to_user(user_id:int, role_id: int, db:Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    role = db.query(Role).filter(Role.id == role_id).first()
    if user and role:
        user.roles.append(role)
        db.add(user)
        db.commit()
        db.refresh(user)
        return {"message":"role added to user"}
    return HTTPException(status_code = status.HTTP_400_BAD_REQUEST, detail= "User or role not found")


@user_route.post("/add_role", status_code=status.HTTP_201_CREATED)
async def create_role(role_data:RoleCreateSchema, db:Session = Depends(get_db)):
    role = db.query(Role).filter(Role.name == role_data.name).first()
    if not role:
        role = Role(name=role_data.name)
    permissions = db.query(Permission).filter(Permission.id.in_(role_data.permissions)).all()
    role.permissions.extend(permissions)
    db.add(role)
    db.commit()
    db.refresh(role)
    return {"message": "role added successfully"}



