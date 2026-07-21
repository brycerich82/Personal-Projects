from media import Media
from updates_time import updates_time


class Movie(Media):
    def __init__(
        self,
        title: str,
        director: str,
        time: float,
        time_watched: float = 0.0,
        main_character: str = "",
        main_actor: str = "",
        media_type: str = "movie",
    ) -> None:
        super().__init__(title, media_type)
        self.director = director
        self.time = time
        self.time_watched = time_watched
        self.main_character = main_character
        self.main_actor = main_actor

    @property
    def time_left(self) -> float:
        return max(self.time - self.time_watched, 0.0)

    @property
    def percent_watched(self) -> float:
        if self.time <= 0:
            return 100.0
        return min(self.time_watched / self.time, 1.0) * 100

    @updates_time
    def watch(self, hours: float) -> None:
        print(f"> Playing '{self.title}'...")

    def __str__(self) -> str:
        return f"{super().__str__()} - {self.time_left:.1f}h left"


if __name__ == "__main__":
    movie1 = Movie(
        "Inception", "Christopher Nolan", 2.5, 1.0, "Dom Cobb", "Leonardo DiCaprio"
    )
    print(
        f"{movie1.title} by {movie1.director}: {movie1.time_left:.2f} hours left\n"
        f"{movie1.main_character} played by {movie1.main_actor}\n"
        f"{movie1.percent_watched:.2f}%"
    )
