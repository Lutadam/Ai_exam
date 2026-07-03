from db.query_helpers import fetch_all, execute


def get_all_modules():
    return fetch_all("SELECT * FROM module")


def create_module(module_name: str):
    execute("INSERT INTO module (ModuleName) VALUES (%s)", (module_name,))


def update_module(module_id: int, module_name: str):
    execute("UPDATE module SET ModuleName = %s WHERE ModuleId = %s", (module_name, module_id))


def delete_module(module_id: int):
    execute("DELETE FROM module WHERE ModuleId = %s", (module_id,))
