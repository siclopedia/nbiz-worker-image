# NBtool worker image v2: the official worker-comfyui base with the two
# custom node packs NBtool uses baked in at /comfyui/custom_nodes, plus
# their Python dependencies. No ENTRYPOINT override and no volume linking:
# the container starts exactly like the stock worker-comfyui image, which
# is the layout that passed the build-time smoke test below.
FROM runpod/worker-comfyui:5.10.0-base

RUN git clone --depth 1 https://github.com/ltdrdata/ComfyUI-Impact-Pack.git /comfyui/custom_nodes/ComfyUI-Impact-Pack \
    && git clone --depth 1 https://github.com/Fannovel16/comfyui_controlnet_aux.git /comfyui/custom_nodes/comfyui_controlnet_aux \
    && uv pip install -r /comfyui/custom_nodes/ComfyUI-Impact-Pack/requirements.txt \
    && uv pip install ultralytics \
    && uv pip install -r /comfyui/custom_nodes/comfyui_controlnet_aux/requirements.txt \
    && uv pip install timm

# Build-time smoke test: start ComfyUI once (CPU) with both packs in place
# so a broken dependency or node import fails HERE, not on a live worker.
RUN cd /comfyui && timeout 300 python main.py --quick-test-for-ci --cpu
