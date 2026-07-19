from datetime import datetime


def log_middleware(context):

    log = (
        f"[{datetime.now()}] "
        f"رسالة من {context.name} ({context.user_id}): {context.message}"
    )

    print("📝", log)
