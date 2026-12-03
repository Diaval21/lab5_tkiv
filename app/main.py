from fastapi import FastAPI, HTTPException

app = FastAPI()

users = {
    1: {"id": 1, "name": "Sam"},
    2: {"id": 2, "name": "Dean"}
}


@app.get("/")
def root():
    return {"message": "Hello, World!"}


@app.get("/users")
def get_users():
    return list(users.values())


@app.get("/users/{user_id}")
def get_user(user_id: int):
    user = users.get(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return user


@app.post("/users", status_code=201)
def create_user(user_id: int, name: str):
    if user_id in users:
        raise HTTPException(status_code=409, detail="User already exists")

    user = {"id": user_id, "name": name}
    users[user_id] = user

    return user