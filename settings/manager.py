import config


class Settings:

    def __init__(self):

        self.bot_name = config.BOT_NAME
        self.version = config.VERSION
        self.debug = config.DEBUG
        self.database_path = config.DATABASE_PATH
        self.page_access_token = config.PAGE_ACCESS_TOKEN
        self.verify_token = config.VERIFY_TOKEN
        self.admins = config.ADMINS
        self.language = config.LANGUAGE


    def get(self, name):

        return getattr(self, name, None)


    def set(self, name, value):

        setattr(self, name, value)


settings = Settings()
