import importlib
import pkgutil

from fastapi import APIRouter, FastAPI

from src import controllers

def load_routers(app: FastAPI) -> None:
    """
    Automatically discovers and registers all routers
    inside the controllers package.
    """

    package_path = controllers.__path__
    for module_info in pkgutil.walk_packages(
        package_path,
        prefix=f"{controllers.__name__}."
    ):

        module_name = module_info.name
        # Skip non-controller files
        if not module_name.endswith("_controller"):
            continue

        module = importlib.import_module(module_name)

        router = getattr(module, "router", None)

        if isinstance(router, APIRouter):

            prefix = build_router_prefix(module_name)

            app.include_router(
                router,
                prefix=prefix
            )

            # print(f"Loaded router: {module_name}")


def build_router_prefix(module_name: str) -> str:
    """
    Example:

    controllers.auth.v1.auth_controller
    -> /auth/v1
    """

    parts = module_name.split(".")

    return "/" + "/".join(parts[1:-1])