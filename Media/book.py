from media import Media
from update_page import update_page


class Book(Media):
    def __init__(
        self,
        title: str,
        author: str,
        pages: int,
        pages_read: int = 0,
        media_type: str = "book",
    ) -> None:
        super().__init__(title, media_type)
        self.author = author
        self.pages = pages
        self.pages_read = pages_read

    @property
    def pages_left(self) -> int:
        return max(self.pages - self.pages_read, 0)

    @property
    def percent_read(self) -> float:
        if self.pages <= 0:
            return 100.0
        return min(self.pages_read / self.pages, 1.0) * 100

    @update_page
    def read(self, pages: int) -> None:
        print(f"> Reading '{self.title}'...")

    def __str__(self) -> str:
        return f"{super().__str__()} - {self.pages_left} pages left"


if __name__ == "__main__":
    book1 = Book("Atomic Habits", "James Clear", 320, 100)
    print(
        f"{book1.title} by {book1.author}: {book1.pages_left} pages left\n{book1.percent_read:.2f}%"
    )
