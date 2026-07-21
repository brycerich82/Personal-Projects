class Media:
    def __init__(self, title: str, media_type: str) -> None:
        self.title = title
        self.type = media_type

    def __str__(self) -> str:
        return f"{self.title} ({self.type})"
