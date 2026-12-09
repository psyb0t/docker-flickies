# syntax=docker/dockerfile:1.7

FROM psyb0t/torchbase:py3.12-torch2.14-latest-cpu-ubuntu24.04
LABEL io.modelcontextprotocol.server.name="io.github.psyb0t/flickies"

USER root
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    HF_HOME=/data/hf

RUN apt-get update && apt-get install -y --no-install-recommends \
        ffmpeg imagemagick fonts-dejavu-core curl ca-certificates libgl1 libglib2.0-0t64 \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.11.15@sha256:e590846f4776907b254ac0f44b5b380347af5d90d668138ca7938d1b0c2f98d3 /uv /usr/local/bin/uv

WORKDIR /app

# Keep Torchbase's Torch installed while adding Flickies and its dependencies.
COPY pyproject.toml uv.lock ./
COPY src ./src
COPY requirements-heavy-cpu.txt ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv export --frozen --no-dev --no-emit-project --quiet --output-file /tmp/flickies-api.txt \
    && uv pip install --python "$VIRTUAL_ENV/bin/python" --require-hashes --no-deps -r /tmp/flickies-api.txt \
    && uv pip install --python "$VIRTUAL_ENV/bin/python" --no-deps . \
    && rm /tmp/flickies-api.txt \
    && uv pip install --no-config --python "$VIRTUAL_ENV/bin/python" \
        --torch-backend cpu --require-hashes --no-deps -r requirements-heavy-cpu.txt \
    && uv pip check --python "$VIRTUAL_ENV/bin/python"

# BasicSR imports a torchvision path removed in torchvision 0.17.
RUN sed -i 's|from torchvision.transforms.functional_tensor import rgb_to_grayscale|from torchvision.transforms.functional import rgb_to_grayscale|' \
        "$VIRTUAL_ENV/lib/python3.12/site-packages/basicsr/data/degradations.py" \
    && python -c "import torch; from basicsr.data import degradations; assert torch.__version__ == '2.14.0+cpu'"

COPY engines.json /app/engines.json
COPY --chmod=755 entrypoint.sh /app/entrypoint.sh
RUN install -d -o 1000 -g 1000 /data

WORKDIR /data
USER 1000:1000
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=3s --start-period=30s CMD ["python", "-c", "import os; from urllib.request import urlopen; urlopen('http://127.0.0.1:' + os.getenv('FLICKIES_PORT', '8000') + '/healthz', timeout=2).close()"]
ENTRYPOINT ["/app/entrypoint.sh"]
