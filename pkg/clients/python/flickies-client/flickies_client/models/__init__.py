"""Contains all the data models used in inputs/outputs"""

from .base_video_input_request import BaseVideoInputRequest
from .base_video_output_request import BaseVideoOutputRequest
from .base_video_output_request_output_format import BaseVideoOutputRequestOutputFormat
from .engine_info import EngineInfo
from .engine_list import EngineList
from .error_body import ErrorBody
from .error_body_details import ErrorBodyDetails
from .face_tracking_options import FaceTrackingOptions
from .face_tracking_options_preset import FaceTrackingOptionsPreset
from .health_response import HealthResponse
from .job_accepted_response import JobAcceptedResponse
from .job_status_response import JobStatusResponse
from .job_status_response_error_type_0 import JobStatusResponseErrorType0
from .job_status_response_result_type_0 import JobStatusResponseResultType0
from .job_status_response_status import JobStatusResponseStatus
from .normalized_video_region import NormalizedVideoRegion
from .staged_output_response import StagedOutputResponse
from .timed_word import TimedWord
from .unload_result import UnloadResult
from .url_output_response import UrlOutputResponse
from .video_analyze_request import VideoAnalyzeRequest
from .video_compose_request import VideoComposeRequest
from .video_compose_request_audio import VideoComposeRequestAudio
from .video_compose_request_layout import VideoComposeRequestLayout
from .video_concat_request import VideoConcatRequest
from .video_crop_request import VideoCropRequest
from .video_crop_request_mode import VideoCropRequestMode
from .video_face_tracks_request import VideoFaceTracksRequest
from .video_face_tracks_request_preset import VideoFaceTracksRequestPreset
from .video_frames_request import VideoFramesRequest
from .video_info_response import VideoInfoResponse
from .video_overlay_request import VideoOverlayRequest
from .video_reframe_request import VideoReframeRequest
from .video_reframe_request_audio import VideoReframeRequestAudio
from .video_reframe_request_preset import VideoReframeRequestPreset
from .video_restore_request import VideoRestoreRequest
from .video_restore_request_engine import VideoRestoreRequestEngine
from .video_scale_request import VideoScaleRequest
from .video_scenes_request import VideoScenesRequest
from .video_scenes_request_artifacts import VideoScenesRequestArtifacts
from .video_subtitles_request import VideoSubtitlesRequest
from .video_subtitles_request_mode import VideoSubtitlesRequestMode
from .video_thumbnail_grid_request import VideoThumbnailGridRequest
from .video_thumbnail_grid_request_layout import VideoThumbnailGridRequestLayout
from .video_transcode_request import VideoTranscodeRequest
from .video_transcode_request_gif_options_type_0 import VideoTranscodeRequestGifOptionsType0
from .video_transcode_request_gif_options_type_0_palette_mode import VideoTranscodeRequestGifOptionsType0PaletteMode
from .video_transcode_request_output_format import VideoTranscodeRequestOutputFormat
from .video_transition import VideoTransition
from .video_transition_effect import VideoTransitionEffect
from .video_trim_request import VideoTrimRequest

__all__ = (
    "BaseVideoInputRequest",
    "BaseVideoOutputRequest",
    "BaseVideoOutputRequestOutputFormat",
    "EngineInfo",
    "EngineList",
    "ErrorBody",
    "ErrorBodyDetails",
    "FaceTrackingOptions",
    "FaceTrackingOptionsPreset",
    "HealthResponse",
    "JobAcceptedResponse",
    "JobStatusResponse",
    "JobStatusResponseErrorType0",
    "JobStatusResponseResultType0",
    "JobStatusResponseStatus",
    "NormalizedVideoRegion",
    "StagedOutputResponse",
    "TimedWord",
    "UnloadResult",
    "UrlOutputResponse",
    "VideoAnalyzeRequest",
    "VideoComposeRequest",
    "VideoComposeRequestAudio",
    "VideoComposeRequestLayout",
    "VideoConcatRequest",
    "VideoCropRequest",
    "VideoCropRequestMode",
    "VideoFaceTracksRequest",
    "VideoFaceTracksRequestPreset",
    "VideoFramesRequest",
    "VideoInfoResponse",
    "VideoOverlayRequest",
    "VideoReframeRequest",
    "VideoReframeRequestAudio",
    "VideoReframeRequestPreset",
    "VideoRestoreRequest",
    "VideoRestoreRequestEngine",
    "VideoScaleRequest",
    "VideoScenesRequest",
    "VideoScenesRequestArtifacts",
    "VideoSubtitlesRequest",
    "VideoSubtitlesRequestMode",
    "VideoThumbnailGridRequest",
    "VideoThumbnailGridRequestLayout",
    "VideoTranscodeRequest",
    "VideoTranscodeRequestGifOptionsType0",
    "VideoTranscodeRequestGifOptionsType0PaletteMode",
    "VideoTranscodeRequestOutputFormat",
    "VideoTransition",
    "VideoTransitionEffect",
    "VideoTrimRequest",
)
