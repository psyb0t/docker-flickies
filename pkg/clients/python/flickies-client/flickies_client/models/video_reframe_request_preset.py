from enum import Enum


class VideoReframeRequestPreset(str, Enum):
    PORTRAIT_FIT = "portrait_fit"
    WEBCAM_SPLIT = "webcam_split"

    def __str__(self) -> str:
        return str(self.value)
