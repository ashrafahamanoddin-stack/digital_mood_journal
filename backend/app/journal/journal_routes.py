from fastapi import APIRouter
from app.journal.journal_controller import (
    add_journal_entry,
    get_journal_entries,
    update_journal_entry,
    delete_journal_entry
)
from app.journal.journal_schemas import JournalEntry
from app.utils.db import journal_collection  # Import para makagamit ng direct query

router = APIRouter(prefix="/journal-api", tags=["Journal"])

@router.post("/add")
async def add_entry(entry: JournalEntry):
    return await add_journal_entry(entry)

@router.get("/all")
async def get_entries():
    return await get_journal_entries()

@router.put("/update/{entry_id}")
async def update_entry(entry_id: str, entry: JournalEntry):
    return await update_journal_entry(entry_id, entry)

@router.delete("/delete/{entry_id}")
async def delete_entry(entry_id: str):
    return await delete_journal_entry(entry_id)

# --- Add this route for filtering by mood ---
@router.get("/filter/mood/{mood}")
async def get_entries_by_mood(mood: str):
    entries = await journal_collection.find({"mood": mood}).to_list(length=None)
    # Convert ObjectId to string for JSON serialization
    for e in entries:
        e["_id"] = str(e["_id"])
    return {"entries": entries}
