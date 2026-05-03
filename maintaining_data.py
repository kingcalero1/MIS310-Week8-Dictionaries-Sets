contacts = {
    'jsmith@mymail.com': '801-555-1223',
    'jdoe12@mymail.com': '801-555-9887'
}

print("+ add  - delete  * display  / quit  ? help")

command = input("action: ")

while command not in ("", "/"):

    if command == "+":
        email = input("Email of contact to add/update: ")
        phone = input("Phone of contact: ")
        contacts[email] = phone

    elif command == "-":
        email = input("Email of contact to delete: ")

        if email in contacts:
            del contacts[email]
        else:
            print("Error: email not found in contacts")

    elif command == "*":
        for email, phone in contacts.items():
            print(email, phone, sep="\t")

    elif command == "?":
        print("+ add  - delete  * display  / quit  ? help")

    else:
        print("Unknown command")

    command = input("action: ")

print("Program ended.")
