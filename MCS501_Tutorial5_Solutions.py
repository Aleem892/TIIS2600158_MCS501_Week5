
### MCS501 Programming Principles
### Tutorial 5a

import os


# ==========================================
# TASK 1 - RECTANGLE CLASS
# ==========================================

print("\n========== TASK 1 ==========")


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


rectangle = Rectangle(6, 4)
rect_area = rectangle.area()

print("rect_area =", rect_area)


# ==========================================
# TASK 2 - BOOK CLASS
# ==========================================

print("\n========== TASK 2 ==========")


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def get_info(self):
        return f"{self.title} by {self.author}"

    def change_title(self, new_title):
        self.title = new_title


book = Book("Python Basics", "Jane Doe")
book.change_title("Advanced Python")

print(book.get_info())


# ==========================================
# TASK 3 - DEVICE CLASS
# ==========================================

print("\n========== TASK 3 ==========")


class SimpleDevice:
    category = "Electronics"

    def __init__(self, name):
        self.name = name
        self.device_type = SimpleDevice.category


device = SimpleDevice("Smartphone")

print(f"Name: {device.name}, Device Type: {device.device_type}")


# ==========================================
# TASK 4 - EXTENDED DEVICE CLASS
# ==========================================

print("\n========== TASK 4 ==========")


class Device:
    category = "Electronics"

    def __init__(self, name):
        self.name = name
        self.device_type = Device.category

    def get_name(self):
        return self.name

    def get_type(self):
        return self.device_type

    def set_type(self, new_type):
        self.device_type = new_type

    def connect_to(self, other_device):
        return f"{self.name} connected to {other_device.name}"

    def clone(self):
        return Device(self.name + " Clone")


device1 = Device("Smartphone")
device2 = Device("Laptop")

device1.set_type("Mobile Device")

print(device1.connect_to(device2))

cloned_device = device1.clone()

print(cloned_device.get_name())
print(cloned_device.get_type())


# ==========================================
# TASK 5 - WORD FREQUENCY
# ==========================================

print("\n========== TASK 5 ==========")

try:
    with open("novel_excerpt.txt", "r") as file:
        text = file.read()

    text = text.lower()

    freedom_count = text.count("freedom")

    print("The word 'freedom' appears", freedom_count, "times.")

except FileNotFoundError:
    print("novel_excerpt.txt was not found.")


# ==========================================
# TASK 6 - LONGEST LINE
# ==========================================

print("\n========== TASK 6 ==========")

try:
    with open("quotes.txt", "r") as file:
        lines = file.readlines()

    longest_line = ""

    for line in lines:
        if len(line) > len(longest_line):
            longest_line = line

    print("Longest line:")
    print(longest_line.strip())

except FileNotFoundError:
    print("quotes.txt was not found.")


# ==========================================
# TASK 7 - HIGHEST STUDENT SCORE
# ==========================================

print("\n========== TASK 7 ==========")

try:
    highest_score = -1
    highest_student = ""

    with open("students_scores.csv", "r") as file:
        lines = file.readlines()

    for line in lines:
        name, score = line.strip().split(",")

        score = int(score)

        if score > highest_score:
            highest_score = score
            highest_student = name

    print("Student with highest score:", highest_student)

except FileNotFoundError:
    print("students_scores.csv was not found.")


# ==========================================
# TASK 8 - SAFE FILE COPY
# ==========================================

print("\n========== TASK 8 ==========")


def safe_copy(source, destination):
    try:
        assert os.path.exists(source), "Source file does not exist."

        with open(source, "r") as source_file:
            content = source_file.read()

        if content == "":
            print("Warning: Source file is empty.")

        if os.path.exists(destination):
            print("Warning: Destination file already exists and will be overwritten.")

        with open(destination, "w") as destination_file:
            destination_file.write(content)

        print("File copied successfully.")

    except AssertionError:
        print("Error: Source file not found.")

    except FileNotFoundError:
        print("Error: Source file not found.")

    except PermissionError:
        print("Error: Permission denied.")

    except Exception as error:
        print("Error:", error)


safe_copy("data.txt", "backup.txt")

class Note:
    def __init__(self, id: int, text: str):
        self.id = id
        self.text = text

    def __str__(self):
        return f"[{self.id}] {self.text}"


### Tutorial 5b

class Notebook:
    def __init__(self):
        self.notes = []

    def add(self, text: str) -> Note:
        note_id = len(self.notes) + 1
        new_note = Note(note_id, text)
        self.notes.append(new_note)
        return new_note

    def all(self) -> list[Note]:
        return self.notes


def show_usage():
    print("Usage:")
    print("  add <text>  - Add a new note")
    print("  list        - List all notes")
    print("  exit        - Exit the program")


def main():
    notebook = Notebook()

    print("Tiny Notes Manager")
    print("------------------")
    show_usage()

    while True:
        command = input("\nEnter command: ").strip()

        if command.lower() == "exit":
            print("Goodbye!")
            break

        elif command.lower() == "list":
            notes = notebook.all()

            if len(notes) == 0:
                print("No notes available.")
            else:
                for note in notes:
                    print(note)

        elif command.lower().startswith("add "):
            text = command[4:].strip()

            if text:
                new_note = notebook.add(text)
                print("Note added:", new_note)
            else:
                print("Error: Note text cannot be empty.")

        else:
            print("Invalid command.")
            show_usage()


if __name__ == "__main__":
    main()