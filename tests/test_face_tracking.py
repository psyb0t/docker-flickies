from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from flickies.face_tracking import Detection, FaceTracking, Region, build_tracks, webcam_layouts
from flickies.server import build_app


def _face(x: float, y: float, width: float = 0.06, height: float = 0.12) -> Detection:
    return Detection(Region(x=x, y=y, width=width, height=height), 0.9)


def test_webcam_requires_sustained_inset_and_handles_scene_changes() -> None:
    inset = _face(0.06, 0.75)
    large = _face(0.35, 0.25, 0.25, 0.48)
    samples = [
        (float(i), detections)
        for i, detections in enumerate(
            [[inset, large], [inset, large], [inset, large], [], [large], [large], [large], [inset]]
        )
    ]
    tracks = build_tracks(samples)
    layouts = webcam_layouts(samples, tracks, FaceTracking(preset="webcam"), 8.0, 1.0)
    assert [(span.start_sec, span.end_sec, span.layout) for span in layouts] == [
        (0.0, 3.0, "webcam_overlay"),
        (3.0, 4.0, "no_camera"),
        (4.0, 7.0, "full_screen"),
        (7.0, 8.0, "unknown"),
    ]
    assert layouts[0].region is not None
    assert layouts[0].region.contains_center(inset.box)


def test_conflicting_corner_faces_stay_unknown() -> None:
    first = _face(0.06, 0.75)
    second = _face(0.86, 0.08)
    samples = [(float(i), [first, second]) for i in range(3)]
    tracks = build_tracks(samples)
    spec = FaceTracking(preset="webcam")
    assert webcam_layouts(samples, tracks, spec, 3, 1)[0].layout == "unknown"


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg required")
def test_routes_render_silent_and_sounding_portrait(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("FLICKIES_ENGINES_FILE", str(Path.cwd() / "engines.json"))
    monkeypatch.setenv("FLICKIES_DATA_DIR", str(tmp_path))
    monkeypatch.delenv("FLICKIES_AUTH_TOKEN", raising=False)
    monkeypatch.setenv("FLICKIES_ENABLED_ENGINES", "none")

    def fake_detect(frames, spec, data_dir):
        return [(t, [_face(0.08, 0.72)] if t < 2 else []) for _, t in frames]

    monkeypatch.setattr("flickies.ffmpeg.detect_samples", fake_detect)
    source = tmp_path / "source.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "testsrc2=size=320x180:rate=12",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:sample_rate=44100",
            "-t",
            "4",
            str(source),
        ],
        check=True,
    )
    with TestClient(build_app()) as client:
        assert client.get("/v1/health").json()["available_engines"] == []
        upload = client.put(
            "/v1/files/source.mp4",
            content=source.read_bytes(),
            headers={"Content-Type": "application/octet-stream"},
        )
        assert upload.is_success
        request = {
            "file_path": "source.mp4",
            "preset": "webcam",
            "sample_interval_sec": 0.5,
            "output_path": "faces.json",
        }
        response = client.post("/v1/video/face_tracks", json=request)
        assert response.is_success, response.text
        report = client.get("/v1/files/faces.json").json()
        assert [span["layout"] for span in report["layouts"]] == ["webcam_overlay", "no_camera"]
        assert report["tracks"][0]["observations"][1]["time_sec"] == pytest.approx(0.5)

        render = {
            "file_path": "source.mp4",
            "preset": "webcam_split",
            "width": 216,
            "height": 384,
            "tracking": {"preset": "webcam", "sample_interval_sec": 0.5},
            "output_path": "portrait.mp4",
        }
        response = client.post("/v1/video/reframe", json=render)
        assert response.is_success, response.text
        meta = client.post("/v1/video/info", json={"file_path": "portrait.mp4"}).json()
        assert (meta["width"], meta["height"], meta["audio_codec"]) == (216, 384, "aac")
        assert meta["duration_sec"] == pytest.approx(4.0, abs=0.1)
        portrait = tmp_path / "portrait.mp4"
        portrait.write_bytes(client.get("/v1/files/portrait.mp4").content)
        pix = [
            subprocess.check_output(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-ss",
                    str(t),
                    "-i",
                    str(portrait),
                    "-frames:v",
                    "1",
                    "-vf",
                    "format=rgb24,crop=1:1:108:96",
                    "-f",
                    "rawvideo",
                    "-",
                ]
            )
            for t in (1, 3)
        ]
        assert max(pix[0]) > 25
        assert max(pix[1]) < 8

        render["audio"] = "none"
        render["output_path"] = "silent.mp4"
        assert client.post("/v1/video/reframe", json=render).is_success
        assert (
            client.post("/v1/video/info", json={"file_path": "silent.mp4"}).json()["audio_codec"]
            is None
        )

        render["top_region"] = {"x": 0.9, "y": 0.7, "width": 0.2, "height": 0.3}
        response = client.post("/v1/video/reframe", json=render)
        assert response.status_code == 400
        assert response.json()["code"] == "BAD_REQUEST"


def test_reframe_rejects_staging_escape(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("FLICKIES_ENGINES_FILE", str(Path.cwd() / "engines.json"))
    monkeypatch.setenv("FLICKIES_DATA_DIR", str(tmp_path))
    monkeypatch.delenv("FLICKIES_AUTH_TOKEN", raising=False)
    with TestClient(build_app()) as client:
        response = client.post(
            "/v1/video/reframe",
            json={"file_path": "../not-staged.mp4", "output_path": "portrait.mp4"},
        )
        assert response.status_code == 400, json.dumps(response.json())
