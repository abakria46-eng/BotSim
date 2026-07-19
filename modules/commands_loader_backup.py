from commands.registry import get_command, get_all
from commands.general import load_general_commands


load_general_commands()


def generate_help():

    commands = get_all()

    text = "📖 الأوامر المتوفرة:\n"

    for command, data in commands.items():

        text += f"{command} - {data['description']}\n"

    return text.strip()


def process_command(user_id, message):

    message = message.strip().lower()

    if message == "/help":

        return generate_help()

    response = get_command(message)

    if response:
        return response

    return "❓ لم أفهم الأمر. اكتب /help للمساعدة."
