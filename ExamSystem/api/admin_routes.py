from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import List
from db.services import admin_module_service, admin_user_service, admin_role_service
from db.services.admin_user_service import delete_user as delete_user_by_id
from auth.dependencies import require_role


router = APIRouter(prefix="/admin", tags=["Admin"], dependencies=[Depends(require_role("Admin"))])

# -------------------------------
# MODULE MODELS & ENDPOINTS
# -------------------------------

class ModuleBase(BaseModel):
    ModuleName: str

class ModuleUpdate(ModuleBase):
    ModuleId: int

@router.get("/modules", response_model=List[dict])
def get_modules():
    return  admin_module_service.get_all_modules()

@router.post("/modules")
def create_module(module: ModuleBase):
    admin_module_service.create_module(module.ModuleName)
    return {"message": "Module created"}

@router.put("/modules/{module_id}")
def update_module(module_id: int, module: ModuleBase):
    admin_module_service.update_module(module_id, module.ModuleName)
    return {"message": "Module updated"}

@router.delete("/modules/{module_id}")
def delete_module(module_id: int):
    admin_module_service.delete_module(module_id)
    return {"message": "Module deleted"}


# -------------------------------
# USER MODELS & ENDPOINTS
# -------------------------------

class UserBase(BaseModel):
    Username: str
    Password: str
    UserRoleId: int

class UserUpdate(UserBase):
    UserId: int

@router.get("/users", response_model=List[dict])
def get_users():
    return admin_user_service.get_all_users()

@router.post("/users")
def create_user(user: UserBase):
    admin_user_service.create_user(user.Username, user.Password, user.UserRoleId)
    return {"message": "User created"}

@router.put("/users/{user_id}")
def update_user(user_id: int, user: UserBase):
    admin_user_service.update_user(user_id, user.Username, user.Password, user.UserRoleId)
    return {"message": "User updated"}

@router.post("/users/{user_id}/delete")
def delete_user(user_id: int):
    delete_user_by_id(user_id)
    return {"message": "User deleted successfully"}


@router.get("/roles", response_model=List[dict])
def get_roles():
    return admin_role_service.get_all_roles()