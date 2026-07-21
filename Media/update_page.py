def update_page(func):
    def wrapper(self, pages, *args, **kwargs):
        if pages < 0:
            raise ValueError("You can't read a negative amount of pages.")

        self.pages_read = min(self.pages_read + pages, self.pages)
        return func(self, pages, *args, **kwargs)

    return wrapper
