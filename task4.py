import sys

contacts = {}

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, args


def input_error(func):
    def wrapper(*args):
        try:
            return func(*args)
        except TypeError:
            return "Invalid number of parameters."
        except KeyError:
            return "Contact not found."
        except ValueError:
            return "Invalid input. Please enter the correct data."
    return wrapper


@input_error
def handle_hello():
    return "How can I help you?"


@input_error
def handle_exit():
    print("Goodbye!")
    sys.exit(0)


@input_error
def handle_help():
    help_text = """
  Available commands:
    hello - Greet the bot
    help - Show this help message
    add <name> <phone> - Add a new contact
    change <name> <new_phone> - Change an existing contact's phone number
    phone <name> - Get the phone number of a contact
    all - List all contacts
    exit | close - Exit the bot
    """
    return help_text


@input_error
def handle_add(name, phone):
    if name in contacts:
        return "Contact already exists. Use 'change' to update the phone number."

    contacts[name] = phone
    return "Contact added."


@input_error
def handle_change(name, new_phone):
    contacts[name] = new_phone
    return "Contact updated."


@input_error
def handle_phone(name):
    return contacts[name]


@input_error
def handle_all():
    if not contacts:
        return "No contacts found."

    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


commands = {
    'hello': handle_hello,
    'help': handle_help,
    'close': handle_exit,
    'exit': handle_exit,
    'add': handle_add,
    'change': handle_change,
    'phone': handle_phone,
    'all': handle_all
}


def main():
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("\nEnter a command: ")
        command, args = parse_input(user_input)

        func = commands.get(command)
        if func:
            print(func(*args))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
