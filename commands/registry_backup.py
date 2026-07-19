COMMANDS = {}


def register(command, response):
    COMMANDS[command] = response


def get_command(command):
    return COMMANDS.get(command)


def get_all():
    return COMMANDS
