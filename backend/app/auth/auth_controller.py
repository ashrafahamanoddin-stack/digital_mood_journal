from fastapi import HTTPException
from app.utils.db import users_collection
from app.utils.password_handler import pwd_context
from app.utils.jwt_handler import create_token

# ---------------- REGISTER ----------------

async def register_user(data):
    existing = await users_collection.find_one({"email": data.email})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    password_to_hash = data.password[:72]
    hashed_pw = pwd_context.hash(password_to_hash)

    user_doc = {
        "email": data.email,
        "password": hashed_pw,
        "full_name": data.full_name,
        "role": "user"
    }

    await users_collection.insert_one(user_doc)
    return {"message": "User registered successfully."}

# ---------------- LOGIN ----------------

async def login_user(data):
    user = await users_collection.find_one({"email": data.email})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    input_password = data.password[:72]

    if not pwd_context.verify(input_password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token_data = {
        "email": user["email"],
        "role": user.get("role", "user")
    }

    token = create_token(token_data)
    return {"access_token": token}
1