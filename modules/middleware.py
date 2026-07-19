class MiddlewareManager:

    def __init__(self):
        self.middlewares = []

    def add(self, middleware):
        self.middlewares.append(middleware)

    def run(self, context):
        for middleware in self.middlewares:
            middleware(context)
