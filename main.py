import pathlib
from datetime import datetime


note_list = []

note_file = "notes.txt"

def add_new_note(note_text) -> bool:
    note_creation_date = datetime.today()
    note_list.append({
        "text": note_text,
        "creation_date": note_creation_date
    })
    return True


def print_note(index: int):
    note = note_list[index]
    formatted_creation_date = note["creation_date"].strftime("%d.%m.%Y %H:%M")

    print(f'{note["text"]}\n - Created on {formatted_creation_date}')

# ascii banner generator
welcome_banner = '''
   __ __    __               __        __ 
  / // /__ / /__  ___ ____  / /  ___  / /_
 / _  / -_) / _ \/ -_) __/ / _ \/ _ \/ __/
/_//_/\__/_/ .__/\__/_/   /_.__/\___/\__/ 
          /_/                              
'''

commands ='''
1) exit - to exit the application
2) add_note - to add a new note
3) print_note [i] - to print note number
4) list_notes - to show all notes
5) help - to print this menu     
'''

current_dir = pathlib.Path(__file__).parent 

def save_notes():
    with open(current_dir/note_file, "w") as file:
        for note in note_list:
            file.write(f'{note["text"]};{note["creation_date"]}\n')


def read_notes() -> list[dict]:
    try:
        with open(current_dir / note_file, "r") as file:
            for line in file:
                text, date = line.strip().split(";")
                creation_date = datetime.strptime(date, "%Y-%m-%d %H:%M:%S.%f")

                note_list.append({
                    "text": text,
                    "creation_date": creation_date
                })
    except FileNotFoundError:
        pass
    return note_list


def list_notes():
    if not note_list:
        print("You have no notes. Please add a note first.")
        return

    for i, note in enumerate(note_list, start=1):
        formatted_date = note["creation_date"].strftime("%d.%m.%Y %H:%M")
        print(f"{i}) {note['text']} - Created on {formatted_date}")


def init():
    global note_list
    note_list = read_notes()
    print(welcome_banner)
    print("\n Hello and welcome to our app\n")
    print(commands)
    print()


def main():
    while True:
        command, *args = input("Please enter command (enter exit to stop): ").strip().split(" ")
        if command == "exit":
            print("Goodbye")
            save_notes()
            break
        elif command == "add_note":
            text = input("Please enter note text: ")
            if add_new_note(text):
                print("\n Note added successfully")
            else:
                print("\n Error while adding a note \n")
        elif command == "help":
            print(commands)
        elif command == "print_note":
            index =int(args[0])-1
            if index < 0 or index >= len(note_list):
                print("Please enter a valid note number")
                continue
            print_note(index)
        elif command == "list_notes":
            list_notes()    


if __name__ == "__main__":
    init()
    main()
    
