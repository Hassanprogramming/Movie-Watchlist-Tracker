import src.models
import asyncio

from src.common.database.session import AsyncSessionLocal
from src.models.entities.role_entity import RoleEntity


async def seed_roles():
    async with AsyncSessionLocal() as session:

        r1 = RoleEntity(name="user")
        r2 = RoleEntity(name="admin")

        session.add(r1)
        session.add(r2)

        await session.flush()

        print("r1 id:", r1.id)
        print("r2 id:", r2.id)

        await session.commit()


if __name__ == "__main__":
    asyncio.run(seed_roles())