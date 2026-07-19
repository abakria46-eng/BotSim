from commands.registry import register


register(
    "مرحبا",
    "👋 أهلاً بك في BotSim!",
    "ترحيب المستخدم"
)

register(
    "السلام عليكم",
    "🌹 وعليكم السلام ورحمة الله وبركاته.",
    "رد السلام"
)

register(
    "/start",
    "🚀 تم تشغيل BotSim بنجاح.",
    "تشغيل البوت"
)

register(
    "/help",
    None,
    "عرض قائمة الأوامر"
)
