from media import Media
from updates_time import updates_time


class YoutubeVideo(Media):
    def __init__(
        self,
        title: str,
        creator: str,
        time: float,
        time_watched: float = 0.0,
        media_type: str = "video",
    ) -> None:
        super().__init__(title, media_type)
        self.creator = creator
        self.time = time
        self.time_watched = time_watched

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
    video1 = YoutubeVideo(
        "Python Full Course for free 🐍", "Bro Code", 12, 8.33, "video"
    )
    print(
        f"{video1.title} by {video1.creator}: {video1.time_left:.2f} hours left\n{video1.percent_watched:.2f}%"
    )
