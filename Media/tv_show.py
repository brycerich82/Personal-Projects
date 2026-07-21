from media import Media
from update_episode import update_episode


class TVShow(Media):
    def __init__(
        self,
        title: str,
        director: str,
        seasons: int,
        episodes: int,
        episodes_watched: int = 0,
        main_character: str = "",
        main_actor: str = "",
        media_type: str = "tv show",
    ) -> None:
        super().__init__(title, media_type)
        self.director = director
        self.seasons = seasons
        self.episodes = episodes
        self.episodes_watched = episodes_watched
        self.main_character = main_character
        self.main_actor = main_actor

    @property
    def total_episodes(self) -> int:
        return self.seasons * self.episodes

    @property
    def episodes_left(self) -> int:
        return max(self.total_episodes - self.episodes_watched, 0)

    @property
    def percent_watched(self) -> float:
        if self.total_episodes <= 0:
            return 100.0
        return min(self.episodes_watched / self.total_episodes, 1.0) * 100

    @update_episode
    def watch(self, episodes: int) -> None:
        print(f"> Playing '{self.title}'...")

    def __str__(self) -> str:
        return f"{super().__str__()} - {self.episodes_left} episodes left"


if __name__ == "__main__":
    show1 = TVShow(
        "Breaking Bad", "Vince Gilligan", 5, 13, 20, "Walter White", "Bryan Cranston"
    )
    print(
        f"{show1.title} by {show1.director}: {show1.episodes_left} episodes left\n"
        f"{show1.main_character} played by {show1.main_actor}\n"
        f"{show1.percent_watched:.2f}%"
    )
