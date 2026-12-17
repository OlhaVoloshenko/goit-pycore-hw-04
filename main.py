# def calculate_salary_stats(file_path):
#     try:
#         with open(file_path, 'r', encoding="utf-8") as salaries_file:
#             total_salary = 0
#             count = 0
#             for line in salaries_file:
#                 part = line.strip().split(',')
#                 total_salary += float(part[1])
#                 count += 1
#             average_salary = total_salary / count
#         return total_salary, average_salary
#     except FileNotFoundError:
#         return (f'Missing file {file_path}.')
#     except (ValueError, UnicodeDecodeError):
#         return "Incorrect encoding or data format!"
#     except ZeroDivisionError:
#         return "Your file is empty!"

# Task2
# def get_cats_info(path):
#     try:
#         with open(path, 'r', encoding="utf-8") as cats_info:
#             cat_info = []
#             for cat in cats_info:
#                 cat_line_info = cat.strip().split(',')
#                 cat_id, name, age = cat_line_info
#                 cat_info.append({"id": cat_id, "name": name, "age": age})
#         return cat_info
#     except (FileNotFoundError, ValueError, UnicodeDecodeError):
#         return []

# Task3
# pass

# Task4

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.lower()
    return cmd, *args

def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    name, phone = args
    if name in contacts:
        contacts[name] = phone
    else:
        return "Contact not found."
    return "Contacts update"

def show_phone(args, contacts):
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found."

def show_all(contacts):
    if not contacts:
        return "No contacts saved."
    all_contacts = []
    for name, phone in contacts.items():
        all_contacts.append(f"{name}: {phone}")
    return "\n".join(all_contacts)  

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()


