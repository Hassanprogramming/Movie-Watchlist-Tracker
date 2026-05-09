from fastapi import Depends, HTTPException

from common.security.dependencies import get_current_user


def require_permission(permission_name: str):

    async def checker(user = Depends(get_current_user)):

        user_permissions = {
            perm.name for perm in user.role.permissions
        }

        if permission_name not in user_permissions:
            raise HTTPException(
                status_code=403,
                detail="Missing permission"
            )

        return user

    return checker