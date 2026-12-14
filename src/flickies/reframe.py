from __future__ import annotations

from collections.abc import Sequence

from flickies.face_tracking import LayoutSpan, Reframe, Region


def _fit(width: int, height: int, background: str) -> str:
    size = f"{width}:{height}"
    return (
        f"scale={size}:force_original_aspect_ratio=decrease:force_divisible_by=2,"
        f"pad={size}:(ow-iw)/2:(oh-ih)/2:color=0x{background},setsar=1"
    )


def reframe_graph(spec: Reframe, duration: float, layouts: Sequence[LayoutSpan]) -> str:
    spans = [
        (span.start_sec, span.end_sec, span.region) for span in layouts if span.region is not None
    ]
    if spec.top_region:
        spans = [(0.0, duration, spec.top_region)]

    full = _fit(spec.width, spec.height, spec.background)
    if not spans:
        return f"[0:v]{full}[video]"

    top_height = max(2, round(spec.height * spec.top_ratio / 2) * 2)
    bottom_height = spec.height - top_height
    split = _split_graph(spec, top_height, bottom_height, spans)
    if len(spans) == 1 and spans[0][0] == 0 and spans[0][1] >= duration:
        return f"[0:v]setpts=PTS-STARTPTS,split[head][scene];{split}[video]"

    visible = "+".join(f"gte(t,{start:.6f})*lt(t,{end:.6f})" for start, end, _ in spans)
    return (
        "[0:v]setpts=PTS-STARTPTS,split=3[head][scene][original];"
        f"{split}[stacked];[original]{full}[fallback];"
        f"[fallback][stacked]overlay=shortest=1:enable='{visible}'[video]"
    )


def _split_graph(
    spec: Reframe, top_height: int, bottom_height: int, spans: Sequence[tuple[float, float, Region]]
) -> str:
    width = max(region.width for _, _, region in spans)
    height = max(region.height for _, _, region in spans)
    bounds = spec.tracking.search_region if spec.tracking else None
    x_expr = _coordinates(spans, width, bounds, horizontal=True)
    y_expr = _coordinates(spans, height, bounds, horizontal=False)
    top = _fit(spec.width, top_height, spec.background)
    bottom = _fit(spec.width, bottom_height, spec.background)
    crop = f"crop=w='max(2,trunc(iw*{width:.9f}/2)*2)':h='max(2,trunc(ih*{height:.9f}/2)*2)'"
    return (
        f"[head]{crop}:x='{x_expr}':y='{y_expr}':exact=1,{top}[top];"
        f"[scene]{bottom}[bottom];[top][bottom]vstack=shortest=1"
    )


def _coordinates(
    spans: Sequence[tuple[float, float, Region]],
    size: float,
    bounds: Region | None,
    *,
    horizontal: bool,
) -> str:
    dimension = "iw" if horizontal else "ih"
    bounds = bounds or Region(x=0.0, y=0.0, width=1.0, height=1.0)
    lower = bounds.x if horizontal else bounds.y
    upper = lower + (bounds.width if horizontal else bounds.height) - size
    expression = "0"
    for start, end, region in reversed(spans):
        position = region.x if horizontal else region.y
        region_size = region.width if horizontal else region.height
        origin = max(lower, min(upper, position + (region_size - size) / 2))
        expression = f"if(gte(t,{start:.6f})*lt(t,{end:.6f}),{dimension}*{origin:.9f},{expression})"
    return expression
