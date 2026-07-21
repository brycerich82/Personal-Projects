def updates_time(func):
    def wrapper(self, hours, *args, **kwargs):
        if hours < 0:
            raise ValueError("You can't watch a negative amount of time.")

        self.time_watched = min(self.time_watched + hours, self.time)
        return func(self, hours, *args, **kwargs)

    return wrapper
