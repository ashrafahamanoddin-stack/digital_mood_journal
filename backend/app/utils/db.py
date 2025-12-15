from motor.motor_asyncio import AsyncIOMotorClient

# MongoDB connection string
MONGO_URI = "mongodb+srv://ashrafahamanoddin_db_user:affah112002@cluster0.1lr9xez.mongodb.net/digital_mood_journal?retryWrites=true&w=majority"

# Database name
DB_NAME = "digital_mood_journal"

# Connect to MongoDB
client = AsyncIOMotorClient(MONGO_URI)

# Select database
db = client[DB_NAME]

# Collections
journal_collection = db["journal_entries"]
users_collection = db["users"] 
