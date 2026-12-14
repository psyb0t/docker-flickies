from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.video_reframe_request_audio import VideoReframeRequestAudio
from ..models.video_reframe_request_preset import VideoReframeRequestPreset
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.face_tracking_options import FaceTrackingOptions
    from ..models.normalized_video_region import NormalizedVideoRegion


T = TypeVar("T", bound="VideoReframeRequest")


@_attrs_define
class VideoReframeRequest:
    """Fit the entire source to a canvas or place a webcam region above the complete source video.

    Attributes:
        file_path (Union[None, Unset, str]): Staged input path. Provide exactly one input.
        file_url (Union[None, Unset, str]): HTTP(S) input URL.
        output_path (Union[None, Unset, str]): Staged output path in synchronous mode.
        output_url (Union[None, Unset, str]): Presigned PUT URL in synchronous mode.
        async_job (Union[Unset, bool]): Schedule the job and stage the result under jobs/. Default: False.
        webhook_url (Union[None, Unset, str]): Callback URL for asynchronous completion.
        preset (Union[Unset, VideoReframeRequestPreset]):  Default: VideoReframeRequestPreset.PORTRAIT_FIT.
        width (Union[Unset, int]):  Default: 1080.
        height (Union[Unset, int]):  Default: 1920.
        top_ratio (Union[Unset, float]):  Default: 0.5.
        background (Union[Unset, str]):  Default: '000000'.
        audio (Union[Unset, VideoReframeRequestAudio]):  Default: VideoReframeRequestAudio.SOURCE.
        tracking (Union[Unset, FaceTrackingOptions]):
        top_region (Union[Unset, NormalizedVideoRegion]): Rectangle in fractions of the displayed video frame, with
            origin at the top left.
    """

    file_path: Union[None, Unset, str] = UNSET
    file_url: Union[None, Unset, str] = UNSET
    output_path: Union[None, Unset, str] = UNSET
    output_url: Union[None, Unset, str] = UNSET
    async_job: Union[Unset, bool] = False
    webhook_url: Union[None, Unset, str] = UNSET
    preset: Union[Unset, VideoReframeRequestPreset] = VideoReframeRequestPreset.PORTRAIT_FIT
    width: Union[Unset, int] = 1080
    height: Union[Unset, int] = 1920
    top_ratio: Union[Unset, float] = 0.5
    background: Union[Unset, str] = "000000"
    audio: Union[Unset, VideoReframeRequestAudio] = VideoReframeRequestAudio.SOURCE
    tracking: Union[Unset, "FaceTrackingOptions"] = UNSET
    top_region: Union[Unset, "NormalizedVideoRegion"] = UNSET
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

        width = self.width

        height = self.height

        top_ratio = self.top_ratio

        background = self.background

        audio: Union[Unset, str] = UNSET
        if not isinstance(self.audio, Unset):
            audio = self.audio.value

        tracking: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.tracking, Unset):
            tracking = self.tracking.to_dict()

        top_region: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.top_region, Unset):
            top_region = self.top_region.to_dict()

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
        if width is not UNSET:
            field_dict["width"] = width
        if height is not UNSET:
            field_dict["height"] = height
        if top_ratio is not UNSET:
            field_dict["top_ratio"] = top_ratio
        if background is not UNSET:
            field_dict["background"] = background
        if audio is not UNSET:
            field_dict["audio"] = audio
        if tracking is not UNSET:
            field_dict["tracking"] = tracking
        if top_region is not UNSET:
            field_dict["top_region"] = top_region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.face_tracking_options import FaceTrackingOptions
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
        preset: Union[Unset, VideoReframeRequestPreset]
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = VideoReframeRequestPreset(_preset)

        width = d.pop("width", UNSET)

        height = d.pop("height", UNSET)

        top_ratio = d.pop("top_ratio", UNSET)

        background = d.pop("background", UNSET)

        _audio = d.pop("audio", UNSET)
        audio: Union[Unset, VideoReframeRequestAudio]
        if isinstance(_audio, Unset):
            audio = UNSET
        else:
            audio = VideoReframeRequestAudio(_audio)

        _tracking = d.pop("tracking", UNSET)
        tracking: Union[Unset, FaceTrackingOptions]
        if isinstance(_tracking, Unset):
            tracking = UNSET
        else:
            tracking = FaceTrackingOptions.from_dict(_tracking)

        _top_region = d.pop("top_region", UNSET)
        top_region: Union[Unset, NormalizedVideoRegion]
        if isinstance(_top_region, Unset):
            top_region = UNSET
        else:
            top_region = NormalizedVideoRegion.from_dict(_top_region)

        video_reframe_request = cls(
            file_path=file_path,
            file_url=file_url,
            output_path=output_path,
            output_url=output_url,
            async_job=async_job,
            webhook_url=webhook_url,
            preset=preset,
            width=width,
            height=height,
            top_ratio=top_ratio,
            background=background,
            audio=audio,
            tracking=tracking,
            top_region=top_region,
        )

        video_reframe_request.additional_properties = d
        return video_reframe_request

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
