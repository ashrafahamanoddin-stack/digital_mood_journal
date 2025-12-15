from pydantic import BaseModel

class JournalEntry(BaseModel):
    mood: str
    notes: str
    date: str
