import traceback
from datetime import datetime


def handle_error(error):

    timestamp = datetime.now()

    log = (
        f"\n[{timestamp}]\n"
        f"Error: {error}\n"
        f"{traceback.format_exc()}\n"
    )

    with open("logs/errors.log", "a", encoding="utf-8") as file:
        file.write(log)

    return "⚠️ حدث خطأ داخلي. حاول لاحقاً."
