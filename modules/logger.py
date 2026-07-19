from datetime import datetime


def log(level, message):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    line = f"[{now}] [{level}] {message}"

    print(line)

    with open("logs/botsim.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def info(message):
    log("INFO", message)


def warning(message):
    log("WARNING", message)


def error(message):
    log("ERROR", message)
