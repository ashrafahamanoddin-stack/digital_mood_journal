const token = localStorage.getItem("token");

/* ===============================
   ADD JOURNAL ENTRY
================================ */
async function addEntry() {
    const mood = document.getElementById("mood").value;
    const notes = document.getElementById("notes").value;
    const date = document.getElementById("date").value;

    if (!mood || !notes || !date) {
        alert("Please fill in all fields.");
        return;
    }

    const data = { mood, notes, date };

    try {
        const res = await fetch("/journal-api/add", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(data)
        });

        if (!res.ok) {
            const err = await res.text();
            console.error(err);
            alert("Failed to add entry.");
            return;
        }

        document.getElementById("notes").value = "";
        loadEntries();

    } catch (error) {
        console.error(error);
        alert("Server error.");
    }
}

/* ===============================
   LOAD ALL ENTRIES
================================ */
async function loadEntries() {
    try {
        const res = await fetch("/journal-api/all", {
            headers: { "Authorization": `Bearer ${token}` }
        });

        if (!res.ok) {
            alert("Failed to load entries.");
            return;
        }

        const entries = await res.json();
        renderEntries(entries);

    } catch (error) {
        console.error(error);
    }
}

/* ===============================
   RENDER ENTRIES (UI)
================================ */
function renderEntries(entries) {
    const container = document.getElementById("entries");
    container.innerHTML = "";

    if (entries.length === 0) {
        container.innerHTML = "<p>No journal entries found.</p>";
        return;
    }

    entries.forEach(entry => {
        container.innerHTML += `
            <div class="entry-card">
                <div class="entry-header">
                    <span class="entry-date">${entry.date}</span>
                    <span class="entry-mood">${entry.mood}</span>
                </div>

                <div class="entry-notes">${entry.notes}</div>

                <div class="entry-actions">
                    <button onclick="editEntry('${entry._id}')">Edit</button>
                    <button class="delete" onclick="deleteEntry('${entry._id}')">Delete</button>
                </div>
            </div>
        `;
    });
}

/* ===============================
   FILTER BY MOOD
================================ */
async function filterMood(mood) {
    try {
        const res = await fetch(`/journal-api/filter/mood/${mood}`, {
            headers: { "Authorization": `Bearer ${token}` }
        });

        if (!res.ok) {
            alert("Failed to filter entries.");
            return;
        }

        const data = await res.json();
        renderEntries(data.entries);

    } catch (error) {
        console.error(error);
    }
}

/* ===============================
   DELETE ENTRY
================================ */
async function deleteEntry(id) {
    if (!confirm("Delete this entry?")) return;

    try {
        const res = await fetch(`/journal-api/delete/${id}`, {
            method: "DELETE",
            headers: { "Authorization": `Bearer ${token}` }
        });

        if (!res.ok) {
            alert("Failed to delete.");
            return;
        }

        loadEntries();

    } catch (error) {
        console.error(error);
    }
}

/* ===============================
   EDIT ENTRY
================================ */
async function editEntry(id) {
    const newMood = prompt("New mood:");
    const newNotes = prompt("Update notes:");
    const newDate = prompt("Update date (YYYY-MM-DD):");

    if (!newMood || !newNotes || !newDate) {
        alert("All fields are required.");
        return;
    }

    const updateData = {
        mood: newMood,
        notes: newNotes,
        date: newDate
    };

    try {
        const res = await fetch(`/journal-api/update/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(updateData)
        });

        if (!res.ok) {
            alert("Failed to update.");
            return;
        }

        loadEntries();

    } catch (error) {
        console.error(error);
    }
}

/* ===============================
   INITIAL LOAD
================================ */
loadEntries();
