from app.utils.db import users_collection, journal_collection

# Get all users
async def get_all_users():
    users = []
    async for u in users_collection.find({}, {"password": 0}): 
        user_dict = dict(u)
        user_dict["_id"] = str(user_dict["_id"])  # Convert ObjectId to string
        users.append(user_dict)
    return users

# Get all entries
async def get_all_entries():
    entries = []
    async for e in journal_collection.find({}):
        entry_dict = dict(e)
        entry_dict["_id"] = str(entry_dict["_id"])  # Convert ObjectId to string
        entries.append(entry_dict)
    return entries
