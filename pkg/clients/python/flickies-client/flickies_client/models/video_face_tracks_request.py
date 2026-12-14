from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.video_face_tracks_request_preset import VideoFaceTracksRequestPreset
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.normalized_video_region import NormalizedVideoRegion


T = TypeVar("T", bound="VideoFaceTracksRequest")


@_attrs_define
class VideoFaceTracksRequest:
    """Track visible faces across sampled video frames and optionally estimate webcam layout spans.

    Attributes:
        file_path (Union[None, Unset, str]): Staged input path. Provide exactly one input.
        file_url (Union[None, Unset, str]): HTTP(S) input URL.
        output_path (Union[None, Unset, str]): Staged output path in synchronous mode.
        output_url (Union[None, Unset, str]): Presigned PUT URL in synchronous mode.
        async_job (Union[Unset, bool]): Schedule the job and stage the result under jobs/. Default: False.
        webhook_url (Union[None, Unset, str]): Callback URL for asynchronous completion.
        preset (Union[Unset, VideoFaceTracksRequestPreset]):  Default: VideoFaceTracksRequestPreset.BALANCED.
        sample_interval_sec (Union[None, Unset, float]): Override the preset sampling interval. May be increased to
            cover the source within max_samples.
        max_samples (Union[Unset, int]):  Default: 240.
        detection_size (Union[None, Unset, int]): Maximum width or height of detector input in pixels.
        min_confidence (Union[None, Unset, float]):
        min_stable_samples (Union[Unset, int]):  Default: 3.
        search_region (Union[Unset, NormalizedVideoRegion]): Rectangle in fractions of the displayed video frame, with
            origin at the top left.
    """

    file_path: Union[None, Unset, str] = UNSET
    file_url: Union[None, Unset, str] = UNSET
    output_path: Union[None, Unset, str] = UNSET
    output_url: Union[None, Unset, str] = UNSET
    async_job: Union[Unset, bool] = False
    webhook_url: Union[None, Unset, str] = UNSET
    preset: Union[Unset, VideoFaceTracksRequestPreset] = VideoFaceTracksRequestPreset.BALANCED
    sample_interval_sec: Union[None, Unset, float] = UNSET
    max_samples: Union[Unset, int] = 240
    detection_size: Union[None, Unset, int] = UNSET
    min_confidence: Union[None, Unset, float] = UNSET
    min_stable_samples: Union[Unset, int] = 3
    search_region: Union[Unset, "NormalizedVideoRegion"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_path: Union[None, Unset, str]
        if isinstance(self.file_path, Unset):
            file_path = UNSET
        else:
            file_path = self.file_path

        file_url: Union[None, Unset, str]
        if isinstance(self.file_url, Unset):
            file_url = UNSET
        else:
            file_url = self.file_url

        output_path: Union[None, Unset, str]
        if isinstance(self.output_path, Unset):
            output_path = UNSET
        else:
            output_path = self.output_path

        output_url: Union[None, Unset, str]
        if isinstance(self.output_url, Unset):
            output_url = UNSET
        else:
            output_url = self.output_url

        async_job = self.async_job

        webhook_url: Union[None, Unset, str]
        if isinstance(self.webhook_url, Unset):
            webhook_url = UNSET
        else:
            webhook_url = self.webhook_url

        preset: Union[Unset, str] = UNSET
        if not isinstance(self.preset, Unset):
            preset = self.preset.value

        sample_interval_sec: Union[None, Unset, float]
        if isinstance(self.sample_interval_sec, Unset):
            sample_interval_sec = UNSET
        else:
            sample_interval_sec = self.sample_interval_sec

        max_samples = self.max_samples

        detection_size: Union[None, Unset, int]
        if isinstance(self.detection_size, Unset):
            detection_size = UNSET
        else:
            detection_size = self.detection_size

        min_confidence: Union[None, Unset, float]
        if isinstance(self.min_confidence, Unset):
            min_confidence = UNSET
        else:
            min_confidence = self.min_confidence

        min_stable_samples = self.min_stable_samples

        search_region: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.search_region, Unset):
            search_region = self.search_region.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if file_path is not UNSET:
            field_dict["file_path"] = file_path
        if file_url is not UNSET:
            field_dict["file_url"] = file_url
        if output_path is not UNSET:
            field_dict["output_path"] = output_path
        if output_url is not UNSET:
            field_dict["output_url"] = output_url
        if async_job is not UNSET:
            field_dict["async_job"] = async_job
        if webhook_url is not UNSET:
            field_dict["webhook_url"] = webhook_url
        if preset is not UNSET:
            field_dict["preset"] = preset
        if sample_interval_sec is not UNSET:
            field_dict["sample_interval_sec"] = sample_interval_sec
        if max_samples is not UNSET:
            field_dict["max_samples"] = max_samples
        if detection_size is not UNSET:
            field_dict["detection_size"] = detection_size
        if min_confidence is not UNSET:
            field_dict["min_confidence"] = min_confidence
        if min_stable_samples is not UNSET:
            field_dict["min_stable_samples"] = min_stable_samples
        if search_region is not UNSET:
            field_dict["search_region"] = search_region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.normalized_video_region import NormalizedVideoRegion

        d = dict(src_dict)

        def _parse_file_path(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        file_path = _parse_file_path(d.pop("file_path", UNSET))

        def _parse_file_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        file_url = _parse_file_url(d.pop("file_url", UNSET))

        def _parse_output_path(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        output_path = _parse_output_path(d.pop("output_path", UNSET))

        def _parse_output_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        output_url = _parse_output_url(d.pop("output_url", UNSET))

        async_job = d.pop("async_job", UNSET)

        def _parse_webhook_url(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        webhook_url = _parse_webhook_url(d.pop("webhook_url", UNSET))

        _preset = d.pop("preset", UNSET)
        preset: Union[Unset, VideoFaceTracksRequestPreset]
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = VideoFaceTracksRequestPreset(_preset)

        def _parse_sample_interval_sec(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        sample_interval_sec = _parse_sample_interval_sec(d.pop("sample_interval_sec", UNSET))

        max_samples = d.pop("max_samples", UNSET)

        def _parse_detection_size(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        detection_size = _parse_detection_size(d.pop("detection_size", UNSET))

        def _parse_min_confidence(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        min_confidence = _parse_min_confidence(d.pop("min_confidence", UNSET))

        min_stable_samples = d.pop("min_stable_samples", UNSET)

        _search_region = d.pop("search_region", UNSET)
        search_region: Union[Unset, NormalizedVideoRegion]
        if isinstance(_search_region, Unset):
            search_region = UNSET
        else:
            search_region = NormalizedVideoRegion.from_dict(_search_region)

        video_face_tracks_request = cls(
            file_path=file_path,
            file_url=file_url,
            output_path=output_path,
            output_url=output_url,
            async_job=async_job,
            webhook_url=webhook_url,
            preset=preset,
            sample_interval_sec=sample_interval_sec,
            max_samples=max_samples,
            detection_size=detection_size,
            min_confidence=min_confidence,
            min_stable_samples=min_stable_samples,
            search_region=search_region,
        )

        video_face_tracks_request.additional_properties = d
        return video_face_tracks_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
