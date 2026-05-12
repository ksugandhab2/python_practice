class Notebook:
    def __init__(self):
        self.notes=[]
        
    def add_note(self,note):
        self.notes.append(note)

    def show_notes(self):
        for i, note in enumerate(self.notes, start=1):
            print(f"{i}. {note}")

note=Notebook()
note.add_note("1. Buy groceries")
note.add_note("2. Read a book")
note.add_note("3. Call the doctor")
print(note.show_notes())