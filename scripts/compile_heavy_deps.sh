#!/bin/bash
set -euo pipefail

trap 'printf "Dependency compilation failed at line %s.\n" "$LINENO" >&2' ERR

cd "$(dirname "${BASH_SOURCE[0]}")/.."
readonly python_version=3.12
readonly exclude_newer=2026-12-02T00:00:00Z

work_dir=$(mktemp -d)
trap 'rm -f -- "$work_dir/light.txt" "$work_dir/cpu.txt" "$work_dir/cuda.txt"; rmdir -- "$work_dir"' EXIT

uv export --frozen --no-dev --no-emit-project --no-hashes --quiet \
    --output-file "$work_dir/light.txt"

compile_variant() {
    local variant="$1"
    local backend="$2"
    local inherited=(--no-emit-package torch)
    if [[ "$backend" == cu126 ]]; then
        local package
        for package in \
            cuda-bindings cuda-pathfinder cuda-toolkit triton \
            nvidia-cublas-cu12 nvidia-cuda-cupti-cu12 nvidia-cuda-nvrtc-cu12 \
            nvidia-cuda-runtime-cu12 nvidia-cudnn-cu12 nvidia-cufft-cu12 \
            nvidia-cufile-cu12 nvidia-curand-cu12 nvidia-cusolver-cu12 \
            nvidia-cusparse-cu12 nvidia-cusparselt-cu12 nvidia-nccl-cu12 \
            nvidia-nvjitlink-cu12 nvidia-nvshmem-cu12 nvidia-nvtx-cu12; do
            inherited+=(--no-emit-package "$package")
        done
    fi

    cp "requirements-heavy-$variant.txt" "$work_dir/$variant.txt"
    uv --config-file scripts/heavy-deps-uv.toml pip compile \
        --python-version "$python_version" \
        --exclude-newer "$exclude_newer" \
        --torch-backend "$backend" \
        "${inherited[@]}" \
        --generate-hashes \
        --no-annotate \
        --custom-compile-command 'make pkg-compile-heavy' \
        --constraint "$work_dir/light.txt" \
        --override scripts/heavy-deps-overrides.txt \
        --output-file "$work_dir/$variant.txt" \
        "scripts/heavy-deps-$variant.in"
}

compile_variant cpu cpu
compile_variant cuda cu126
mv -- "$work_dir/cpu.txt" requirements-heavy-cpu.txt
mv -- "$work_dir/cuda.txt" requirements-heavy-cuda.txt
