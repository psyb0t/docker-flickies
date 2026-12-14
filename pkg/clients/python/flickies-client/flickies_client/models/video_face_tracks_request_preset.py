from enum import Enum


class VideoFaceTracksRequestPreset(str, Enum):
    BALANCED = "balanced"
    SMALL_FACES = "small_faces"
    WEBCAM = "webcam"

    def __str__(self) -> str:
        return str(self.value)
