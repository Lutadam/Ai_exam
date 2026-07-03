from db.query_helpers import fetch_all


def get_all_roles():
    return fetch_all("SELECT UserRoleId, UserRole FROM userrole")
