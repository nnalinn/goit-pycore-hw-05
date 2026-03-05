def input_error(func):

    def inner(*args, **kwargs):

        try:
            return func(*args, **kwargs)

        except ValueError:
            return "Enter name and phone."

        except KeyError:
            return "Contact not found."

        except IndexError:
            return "Enter the argument for the command."

    return inner


@input_error
def add_contact(args, contacts):

    name, phone = args

    contacts[name] = phone

    return "Contact added."


@input_error
def change_contact(args, contacts):

    name, phone = args

    if name not in contacts:
        raise KeyError

    contacts[name] = phone

    return "Contact updated."


@input_error
def show_phone(args, contacts):

    name = args[0]

    return contacts[name]


@input_error
def show_all(contacts):

    if not contacts:
        return "No contacts."

    result = ""

    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"

    return result


def parse_input(user_input):

    parts = user_input.split()

    command = parts[0]

    args = parts[1:]

    return command, args


def main():

    contacts = {}

    while True:

        user_input = input("Enter a command: ")

        command, args = parse_input(user_input)

        if command in ["exit", "close"]:
            print("Good bye!")
            break

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        else:
            print("Unknown command.")
