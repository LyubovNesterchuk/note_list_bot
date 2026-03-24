import pathlib
from datetime import datetime
from colorama import init

from id_generator import id_generator
from printer_functions import input_colored, print_success, print_error
from classes import NoteUser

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
4) print_all - to show all notes
5) help - to print this menu     
'''

init(autoreset=True)

note_list = []
note_file = "notes.txt"
note_id_generator = id_generator()

users_list = []

def add_new_note(note_text, current_user: NoteUser) -> bool:
    note_creation_date = datetime.today()
    next_id = note_id_generator()
    note_list.append({
        "id": next_id, 
        "text": note_text,
        "creation_date": note_creation_date
    })
    current_user.notes_ids.append(next_id)
    return True


current_dir = pathlib.Path(__file__).parent 

def save_notes():
    with open(current_dir/note_file, "w") as file:
        for note in note_list:
            file.write(f'{note["id"]};{note["text"]};{note["creation_date"].isoformat()}\n')


# def find_top_note_id(notes: list[dict]) -> int:
#     max_id = 0
#     for note in notes:
#         note_id = note['id']
#         if note_id > max_id:
#             max_id = note_id
#     return max_id

# def find_top_note_id_functional(notes: list[dict]) -> int:
#     note_ids = [0]
#     for note in notes:
#         note_ids.append(note['id'])
#     return max(note_ids)

def find_top_note_id_functional(notes: list[dict]) -> int:
    return max([note['id'] for note in notes] + [0])
    

def read_notes() -> list[dict]:
    try:
        with open(current_dir / note_file, "r") as file:
            for line in file:
                #id, text, date = line.strip().split(";")
                #creation_date = datetime.strptime(date, "%Y-%m-%d %H:%M:%S.%f")
                parts = line.strip().split(";")
                if len(parts) != 3:
                    print_error(f"Skipping invalid line: {line.strip()}")
                    continue
                id, text, date = parts
                creation_date = datetime.fromisoformat(date)
                
                note_list.append({
                    "id": int(id),
                    "text": text,
                    "creation_date": creation_date
                })
    except FileNotFoundError:
        pass
    return note_list

def print_note(index: int, current_user: NoteUser):
    note = note_list[index]
    if note["id"] not in current_user.notes_ids:
        print_error("User can not access this note")
        return
    formatted_creation_date = note["creation_date"].strftime("%d.%m.%Y %H:%M")

    print(f'{note["id"]}: {note["text"]}\n - Created on {formatted_creation_date}')

def print_all_notes(current_user: NoteUser):
    for notes_index in range(len(note_list)):
        print_note(notes_index, current_user)
    # if not note_list:
    #     print("You have no notes. Please add a note first.")
    #     return

    # for i, note in enumerate(note_list, start=1):
    #     formatted_date = note["creation_date"].strftime("%d.%m.%Y %H:%M")
    #     print(f"{i}) {note['text']} - Created on {formatted_date}")


def init_note_app():
    global note_list
    note_list = read_notes()
    
    max_note_id = find_top_note_id_functional(note_list)
    global note_id_generator
    note_id_generator = id_generator(max_note_id)

    print(welcome_banner)
    print("\n Hello and welcome to our app\n")
    print(commands)
    print()


def find_user_by_login(login: str) -> NoteUser | None:
    note_user = None
    for user in users_list:
        if user.login == login:
            note_user = user
    return note_user


def get_user() -> NoteUser:
    user_login = input_colored("Please enter your username: ")
    found_user = find_user_by_login(user_login)
    if not found_user:
        print_error("User not found")
        found_user = NoteUser(user_login)
        users_list.append(found_user)
        print_success("Use created")
    return found_user


def main():
    current_user = get_user()

    while True:
        # command, *args = input_colored("Please enter command (enter exit to stop): ").strip().split(" ")
        user_input = input_colored("Please enter command (enter exit to stop): ").strip()
        if not user_input:
            continue
        command, *args = user_input.split(" ")
        
        if command == "exit":
            print("Goodbye")
            save_notes()
            break
        elif command == "add_note":
            text = input_colored("Please enter note text: ")
            if add_new_note(text, current_user):
                print_success("\nNote added successfully \n")
            else:
                print_error("\nError while adding a note \n")
        elif command == "help":
            print(commands)
        elif command == "print_note":
            if len(args) < 1:
                print_error("Please enter a note number")
                continue
            index =int(args[0])-1
            if index < 0 or index >= len(note_list):
                print_error("Please enter a valid note number")
                continue
            print_note(index, current_user)
        elif command == "print_all":
            print_all_notes(current_user)    


if __name__ == "__main__":
    init_note_app()
    main()


# в терміналі: 
# python -m venv .venv
# source .venv/Scripts/activate
# pip install colorama 
# pip freeze > requirements.txt


'''
Як працює весь процес

Програма запускається → викликається init()

Завантажуються нотатки з файлу (read_notes())

Виводиться банер та меню

Основний цикл (main()) чекає команди користувача

add_note → викликається add_new_note()

print_note [i] → викликається print_note(i-1)

list_notes → викликається list_notes()

help → меню команд

exit → викликається save_notes(), програма завершує роботу

Під час виходу всі нотатки з note_list зберігаються у файл (save_notes())
'''