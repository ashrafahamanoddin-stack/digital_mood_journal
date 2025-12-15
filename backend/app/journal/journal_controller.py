from fastapi import HTTPException
from bson import ObjectId
from app.utils.db import journal_collection
from app.journal.journal_schemas import JournalEntry

async def add_journal_entry(entry: JournalEntry):
    data = entry.model_dump()
    result = await journal_collection.insert_one(data)
    return {"message": "Entry added successfully", "id": str(result.inserted_id)}

async def get_journal_entries():
    entries = []
    cursor = journal_collection.find({})
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        entries.append(doc)
    return entries

async def update_journal_entry(entry_id: str, entry: JournalEntry):
    result = await journal_collection.update_one(
        {"_id": ObjectId(entry_id)},
        {"$set": entry.model_dump()}
    )
    if result.modified_count == 1:
        return {"message": "Entry updated successfully"}
    raise HTTPException(status_code=404, detail="Entry not found")

async def delete_journal_entry(entry_id: str):
    result = await journal_collection.delete_one({"_id": ObjectId(entry_id)})
    if result.deleted_count == 1:
        return {"message": "Entry deleted successfully"}
    raise HTTPException(status_code=404, detail="Entry not found")
