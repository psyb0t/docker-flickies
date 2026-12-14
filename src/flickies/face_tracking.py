from __future__ import annotations

import hashlib
import os
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path
from statistics import median
from typing import Annotated, Any, Literal, Self

from pydantic import BaseModel, Field, model_validator

from flickies.errors import CODE_INTERNAL, http_error
from flickies.video_edits import Dimension

TrackingPreset = Literal["balanced", "small_faces", "webcam"]
Layout = Literal["webcam_overlay", "full_screen", "no_camera", "unknown"]
ReframePreset = Literal["portrait_fit", "webcam_split"]
Unit = Annotated[float, Field(strict=True, ge=0, le=1)]
Fraction = Annotated[float, Field(strict=True, gt=0, le=1)]
_TRACKING_DEFAULTS = {
    "balanced": (1.0, 640, 0.8),
    "small_faces": (0.5, 960, 0.7),
    "webcam": (1.0, 960, 0.75),
}
_YUNET_REPOSITORY = "opencv/face_detection_yunet"
_YUNET_REVISION = "3cc26e7f1014a5ee5d74a42acee58bafc9d0a310"
_YUNET_FILE = "face_detection_yunet_2023mar.onnx"
_YUNET_SHA256 = "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4"
_MAX_DETECTIONS = 16
_MIN_TRACK_IOU = 0.15
_CORNER_MARGIN = 0.24
_FULL_SCREEN_MIN_HEIGHT = 0.30
_WEBCAM_MAX_HEIGHT = 0.35
_FACE_CROP_WIDTH = 3.2
_FACE_CROP_HEIGHT = 2.8
_FACE_CROP_Y_OFFSET = 0.25


class Region(BaseModel):
    x: Unit
    y: Unit
    width: Fraction
    height: Fraction

    @model_validator(mode="after")
    def validate_bounds(self) -> Self:
        if self.x + self.width > 1.000000001 or self.y + self.height > 1.000000001:
            raise ValueError("region exceeds the frame")
        return self

    def contains_center(self, box: Region) -> bool:
        return (
            self.x <= box.x + box.width / 2 <= self.x + self.width
            and self.y <= box.y + box.height / 2 <= self.y + self.height
        )

    def iou(self, other: Region) -> float:
        width = max(0.0, min(self.x + self.width, other.x + other.width) - max(self.x, other.x))
        height = max(0.0, min(self.y + self.height, other.y + other.height) - max(self.y, other.y))
        intersection = width * height
        return intersection / (self.width * self.height + other.width * other.height - intersection)


class FaceTracking(BaseModel):
    preset: TrackingPreset = "balanced"
    sample_interval_sec: float | None = Field(default=None, strict=True, ge=0.25, le=60)
    max_samples: int = Field(default=240, strict=True, ge=2, le=1200)
    detection_size: int | None = Field(default=None, strict=True, ge=320, le=1920)
    min_confidence: float | None = Field(default=None, strict=True, ge=0.1, le=1)
    min_stable_samples: int = Field(default=3, strict=True, ge=2, le=30)
    search_region: Region | None = None

    @property
    def interval(self) -> float:
        return self.sample_interval_sec or _TRACKING_DEFAULTS[self.preset][0]

    @property
    def size(self) -> int:
        return self.detection_size or _TRACKING_DEFAULTS[self.preset][1]

    @property
    def confidence(self) -> float:
        return self.min_confidence or _TRACKING_DEFAULTS[self.preset][2]


class Reframe(BaseModel):
    preset: ReframePreset = "portrait_fit"
    width: Dimension = 1080
    height: Dimension = 1920
    top_ratio: float = Field(default=0.5, strict=True, ge=0.15, le=0.85)
    background: str = Field(default="000000", pattern=r"^[a-fA-F0-9]{6}$")
    audio: Literal["source", "none"] = "source"
    tracking: FaceTracking | None = None
    top_region: Region | None = None

    @model_validator(mode="after")
    def validate_layout(self) -> Self:
        if self.preset != "webcam_split" and (self.tracking or self.top_region):
            raise ValueError("tracking and top_region require the webcam_split preset")
        if self.tracking and self.top_region:
            raise ValueError("provide tracking or top_region, not both")
        if self.tracking and self.tracking.preset != "webcam":
            raise ValueError("webcam_split requires the webcam tracking preset")
        return self


@dataclass(frozen=True)
class Detection:
    box: Region
    confidence: float


@dataclass
class Track:
    id: int
    observations: list[tuple[int, float, Detection]] = field(default_factory=list)


@dataclass(frozen=True)
class LayoutSpan:
    layout: Layout
    start_sec: float
    end_sec: float
    region: Region | None


def _model_file(data_dir: Path) -> Path:
    import huggingface_hub

    local = data_dir / "models" / "yunet" / _YUNET_FILE
    if not local.is_file():
        try:
            local = Path(
                huggingface_hub.hf_hub_download(
                    _YUNET_REPOSITORY,
                    _YUNET_FILE,
                    revision=_YUNET_REVISION,
                    local_files_only=os.environ.get("FLICKIES_OFFLINE", "").lower().strip()
                    in {"1", "true", "yes", "on"},
                )
            )
        except (huggingface_hub.errors.HfHubHTTPError, OSError, RuntimeError) as exc:
            raise http_error(500, CODE_INTERNAL, "YuNet weights are unavailable") from exc
    if hashlib.sha256(local.read_bytes()).hexdigest() != _YUNET_SHA256:
        raise http_error(500, CODE_INTERNAL, "YuNet weights failed checksum verification")
    return local


def detect_samples(
    frames: Sequence[tuple[Path, float]], spec: FaceTracking, data_dir: Path
) -> list[tuple[float, list[Detection]]]:
    import cv2

    model = _model_file(data_dir)
    detector = cv2.FaceDetectorYN.create(str(model), "", (320, 320), spec.confidence)
    samples: list[tuple[float, list[Detection]]] = []
    try:
        for path, timestamp in frames:
            image = cv2.imread(str(path))
            if image is None:
                raise http_error(500, CODE_INTERNAL, "could not decode a sampled frame")
            height, width = image.shape[:2]
            detector.setInputSize((width, height))
            _, faces = detector.detect(image)
            detections: list[Detection] = []
            if faces is not None:
                for face in sorted(faces, key=lambda row: float(row[-1]), reverse=True):
                    x, y, w, h = map(float, face[:4])
                    left, top = max(x / width, 0), max(y / height, 0)
                    right, bottom = min((x + w) / width, 1), min((y + h) / height, 1)
                    if left >= right or top >= bottom:
                        continue
                    box = Region(x=left, y=top, width=right - left, height=bottom - top)
                    if spec.search_region and not spec.search_region.contains_center(box):
                        continue
                    detections.append(Detection(box, float(face[-1])))
                    if len(detections) == _MAX_DETECTIONS:
                        break
            samples.append((timestamp, detections))
    except cv2.error as exc:
        raise http_error(500, CODE_INTERNAL, "YuNet inference failed") from exc
    return samples


def build_tracks(samples: Sequence[tuple[float, list[Detection]]]) -> list[Track]:
    tracks: list[Track] = []
    active: list[Track] = []
    for index, (timestamp, detections) in enumerate(samples):
        pairs = [
            (score, track_index, detection_index)
            for track_index, track in enumerate(active)
            for detection_index, detection in enumerate(detections)
            if (score := track.observations[-1][2].box.iou(detection.box)) >= _MIN_TRACK_IOU
        ]
        used_tracks: set[int] = set()
        assigned: dict[int, Track] = {}
        for _, track_index, detection_index in sorted(pairs, reverse=True):
            if track_index not in used_tracks and detection_index not in assigned:
                assigned[detection_index] = active[track_index]
                used_tracks.add(track_index)
        next_active = []
        for detection_index, detection in enumerate(detections):
            track = assigned.get(detection_index)
            if track is None:
                track = Track(len(tracks) + 1)
                tracks.append(track)
            track.observations.append((index, timestamp, detection))
            next_active.append(track)
        active = next_active
    return tracks


def _layout(box: Region, has_search_region: bool) -> Layout:
    x, y = box.x + box.width / 2, box.y + box.height / 2
    corner = min(x, 1 - x) <= _CORNER_MARGIN and min(y, 1 - y) <= _CORNER_MARGIN
    if box.height <= _WEBCAM_MAX_HEIGHT and (corner or has_search_region):
        return "webcam_overlay"
    if box.height >= _FULL_SCREEN_MIN_HEIGHT and min(x, 1 - x) > _CORNER_MARGIN:
        return "full_screen"
    return "unknown"


def _crop_region(boxes: Sequence[Region], bounds: Region | None) -> Region:
    box_width = median([box.width for box in boxes])
    box_height = median([box.height for box in boxes])
    bounds = bounds or Region(x=0.0, y=0.0, width=1.0, height=1.0)
    width = min(bounds.width, box_width * _FACE_CROP_WIDTH)
    height = min(bounds.height, box_height * _FACE_CROP_HEIGHT)
    center_x = median([box.x + box.width / 2 for box in boxes])
    center_y = median([box.y + box.height / 2 for box in boxes]) + box_height * _FACE_CROP_Y_OFFSET
    return Region(
        x=max(bounds.x, min(bounds.x + bounds.width - width, center_x - width / 2)),
        y=max(bounds.y, min(bounds.y + bounds.height - height, center_y - height / 2)),
        width=width,
        height=height,
    )


def webcam_layouts(
    samples: Sequence[tuple[float, list[Detection]]],
    tracks: Sequence[Track],
    spec: FaceTracking,
    duration: float,
    interval: float,
) -> list[LayoutSpan]:
    candidates: list[list[tuple[Layout, int, Region]]] = [[] for _ in samples]
    for track in tracks:
        if len(track.observations) < spec.min_stable_samples:
            continue
        for index, _, detection in track.observations:
            box = detection.box
            candidates[index].append((_layout(box, spec.search_region is not None), track.id, box))

    # Position is evidence of an inset. It cannot identify a speaker or distinguish every replay.
    picks: list[tuple[Layout, int | None, Region | None]] = []
    for (_, detections), options in zip(samples, candidates, strict=True):
        overlays = [option for option in options if option[0] == "webcam_overlay"]
        if len(overlays) == 1:
            picks.append(overlays[0])
        elif len(options) == 1 and len(detections) == 1:
            picks.append(options[0])
        else:
            picks.append(("unknown" if detections else "no_camera", None, None))

    spans: list[LayoutSpan] = []
    start_index = 0
    for end_index in range(1, len(picks) + 1):
        category, track_id, _ = picks[start_index]
        if end_index < len(picks) and picks[end_index][:2] == (category, track_id):
            continue
        start = samples[start_index][0] if start_index else 0.0
        end = min(duration, samples[-1][0] + interval)
        if end_index < len(samples):
            end = min(duration, samples[end_index][0])
        boxes = [box for _, _, box in picks[start_index:end_index] if box is not None]
        if category in ("webcam_overlay", "full_screen") and len(boxes) < spec.min_stable_samples:
            category = "unknown"
        crop = _crop_region(boxes, spec.search_region) if category == "webcam_overlay" else None
        if end > start:
            if spans and crop is None and spans[-1].layout == category:
                start = spans.pop().start_sec
            spans.append(LayoutSpan(category, start, end, crop))
        start_index = end_index
    if spans and spans[-1].end_sec < duration:
        spans.append(LayoutSpan("unknown", spans[-1].end_sec, duration, None))
    return spans


def face_report(
    samples: Sequence[tuple[float, list[Detection]]],
    tracks: Sequence[Track],
    spans: Sequence[LayoutSpan],
    duration: float,
    interval: float,
) -> dict[str, Any]:
    return {
        "model": "yunet",
        "duration_sec": duration,
        "sample_interval_sec": interval,
        "sample_times_sec": [timestamp for timestamp, _ in samples],
        "tracks": [
            {
                "id": track.id,
                "observations": [
                    {
                        "time_sec": timestamp,
                        "confidence": face.confidence,
                        "box": face.box.model_dump(),
                    }
                    for _, timestamp, face in track.observations
                ],
            }
            for track in tracks
        ],
        "layouts": [
            {
                "layout": span.layout,
                "start_sec": span.start_sec,
                "end_sec": span.end_sec,
                "region": span.region.model_dump() if span.region else None,
            }
            for span in spans
        ],
    }
