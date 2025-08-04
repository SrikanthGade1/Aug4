def get_users(context):
    return context.get("/api/users?page=1")

def create_user(context, name, job):
    payload = {"name": name, "job": job}
    return context.post("/api/users", data=payload)

def delete_user(context, user_id):
    return context.delete(f"/api/users/{user_id}")
