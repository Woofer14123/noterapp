import sqlite3
import sys

# connect to SQLite database
conn = sqlite3.connect("notes.db")
c = conn.cursor()

# create table if not exists
c.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")
conn.commit()

def add_note(content):
    c.execute("INSERT INTO notes (content) VALUES (?)", (content,))
    conn.commit()
    print(f"Note added with ID {c.lastrowid}")

def read_note_by_id(note_id):
    c.execute("SELECT id, content, timestamp FROM notes WHERE id=?", (note_id,))
    row = c.fetchone()
    if row:
        print(f"#{row[0]} [{row[2]}]: {row[1]}")
    else:
        print("Note not found.")

def delete_note_by_id(note_id):
    c.execute("DELETE FROM notes WHERE id=?", (note_id,))
    conn.commit()
    if c.rowcount:
        print(f"Note #{note_id} deleted.")
    else:
        print("Note not found.")

def list_notes():
    c.execute("SELECT id, content FROM notes ORDER BY id")
    rows = c.fetchall()
    if rows:
        for row in rows:
            # show only the first five words
            snippet = " ".join(row[1].split()[:5])
            if len(row[1].split()) > 5:
                snippet += "..."
            print(f"#{row[0]}: {snippet}")
    else:
        print("No notes found.")

def main():
    if len(sys.argv) < 2:
        print("Usage: note <text> | read #<id> | delete #<id> | list")
        return

    command = sys.argv[1].lower()

    if command == "note":
        if len(sys.argv) < 3:
            print("Please provide note text.")
        else:
            content = " ".join(sys.argv[2:])
            add_note(content)
    elif command == "read":
        if len(sys.argv) < 3 or not sys.argv[2].startswith("#"):
            print("Usage: read #<id>")
        else:
            read_note_by_id(int(sys.argv[2][1:]))
    elif command == "delete":
        if len(sys.argv) < 3 or not sys.argv[2].startswith("#"):
            print("Usage: delete #<id>")
        else:
            delete_note_by_id(int(sys.argv[2][1:]))
    elif command == "list":
        print("Num: Message")
        list_notes()
    else:
        print("Unknown command.")

if __name__ == "__main__":
    main()