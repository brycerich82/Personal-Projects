def update_episode(func):
    def wrapper(self, episodes, *args, **kwargs):
        if episodes < 0:
            raise ValueError("You can't watch a negative amount of episodes.")

        self.episodes_watched = min(self.episodes_watched + episodes, self.total_episodes)
        return func(self, episodes, *args, **kwargs)

    return wrapper
