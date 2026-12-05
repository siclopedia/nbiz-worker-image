# NBtool worker image v5: the official worker-comfyui base with the
# custom node packs NBtool uses baked in at /comfyui/custom_nodes, plus
# their Python dependencies. v5 adds ComfyUI-ppm (AttentionCouplePPM for
# multi-character regional prompting) and ComfyUI-Inpaint-CropAndStitch
# (InpaintCropImproved / InpaintStitchImproved) on top of v4.
# ComfyUI-ppm is pinned to commit d98e6f0: the base image ships
# ComfyUI 0.34.0, and ppm master imports comfy.text_encoders.moss_image
# and comfy_extras.nodes_moss_image, which do not exist in 0.34.0, so
# the whole pack fails to load. At d98e6f0 every import was verified
# against the ComfyUI 0.34.0 source. Never follow master.
# No ENTRYPOINT override and no volume linking: the container starts
# exactly like the stock worker-comfyui image, which is the layout that
# passed the build-time smoke test below.
FROM runpod/worker-comfyui:5.10.0-base

RUN git clone --depth 1 https://github.com/ltdrdata/ComfyUI-Impact-Pack.git /comfyui/custom_nodes/ComfyUI-Impact-Pack \
    && git clone --depth 1 https://github.com/ltdrdata/ComfyUI-Impact-Subpack.git /comfyui/custom_nodes/ComfyUI-Impact-Subpack \
    && git clone --depth 1 https://github.com/Fannovel16/comfyui_controlnet_aux.git /comfyui/custom_nodes/comfyui_controlnet_aux \
    && git clone https://github.com/pamparamm/ComfyUI-ppm.git /comfyui/custom_nodes/ComfyUI-ppm \
    && git -C /comfyui/custom_nodes/ComfyUI-ppm checkout d98e6f0 \
    && git clone --depth 1 https://github.com/lquesada/ComfyUI-Inpaint-CropAndStitch.git /comfyui/custom_nodes/ComfyUI-Inpaint-CropAndStitch \
    && uv pip install -r /comfyui/custom_nodes/ComfyUI-Impact-Pack/requirements.txt \
    && uv pip install -r /comfyui/custom_nodes/ComfyUI-Impact-Subpack/requirements.txt \
    && uv pip install ultralytics \
    && uv pip install -r /comfyui/custom_nodes/comfyui_controlnet_aux/requirements.txt \
    && uv pip install timm \
    && if [ -f /comfyui/custom_nodes/ComfyUI-ppm/requirements.txt ]; then uv pip install -r /comfyui/custom_nodes/ComfyUI-ppm/requirements.txt; fi \
    && if [ -f /comfyui/custom_nodes/ComfyUI-Inpaint-CropAndStitch/requirements.txt ]; then uv pip install -r /comfyui/custom_nodes/ComfyUI-Inpaint-CropAndStitch/requirements.txt; fi

# Bake the ADetailer detector models into the image. The worker does not
# link models/ultralytics from the network volume, and the detector node
# validates against the files present here, so they must ship in the image.
COPY fetch_models.py /tmp/fetch_models.py
RUN python /tmp/fetch_models.py

# Build-time smoke test: start ComfyUI once (CPU) with both packs in place
# so a broken dependency or node import fails HERE, not on a live worker.
RUN cd /comfyui && timeout 300 python main.py --quick-test-for-ci --cpu

# Strict node check: start ComfyUI and require every node class NBtool
# uses to be present in /object_info. --quick-test-for-ci alone exits 0
# even when a node is missing, so verify explicitly and fail the build.
COPY check_nodes.py /tmp/check_nodes.py
RUN cd /comfyui && (python main.py --cpu --port 8188 >/tmp/comfy.log 2>&1 & echo $! > /tmp/comfy.pid) \
    && python /tmp/check_nodes.py \
    && kill $(cat /tmp/comfy.pid)
