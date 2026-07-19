class Context:

    def __init__(self, user_id, message, name="Unknown"):
        self.user_id = user_id
        self.message = message
        self.name = name

    def reply(self, text):
        return text
