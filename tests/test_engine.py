from engine import BotEngine

bot = BotEngine()

tests = [
    "مرحبا",
    "/start",
    "/help",
    ".admin N8#vQ2!Lm7@Xp91K",
    "2",
    "1",
    "6",
    "1",
    "شيء غير معروف"
]

for msg in tests:
    print("=" * 40)
    print("الرسالة:", msg)
    print("الرد:", bot.process_message("123456", msg, "Abdo"))
