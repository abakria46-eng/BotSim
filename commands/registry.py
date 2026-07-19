COMMANDS = {}


def register(command, response, description="بدون وصف"):

    COMMANDS[command] = {
        "response": response,
        "description": description
    }


def get_command(command):

    data = COMMANDS.get(command)

    if data:
        return data["response"]

    return None


def get_all():

    return COMMANDS
