from fastapi import Depends, HTTPException
from helpers.utils import get_current_user


def has_permission(permission):
    print("permissions", permission)
    def checker(current_user=Depends(get_current_user)):
        user_permissions = [perm.name for perm in current_user.permissions]
        print("permission from user: ", user_permissions)
        for role in current_user.roles:
            for perm in role.permissions:
                user_permissions.append(perm.name)
        print(permission, user_permissions)
        if not permission in user_permissions:
            raise HTTPException(status_code=403, detail="You don't have access")
        return True
    return checker