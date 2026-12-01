# NBtool worker image v3: the official worker-comfyui base with the two
# custom node packs NBtool uses baked in at /comfyui/custom_nodes, plus
# their Python dependencies. No ENTRYPOINT override and no volume linking:
# the container starts exactly like the stock worker-comfyui image, which
# is the layout that passed the build-time smoke test below.
FROM runpod/worker-comfyui:5.10.0-base

RUN git clone --depth 1 https://github.com/ltdrdata/ComfyUI-Impact-Pack.git /comfyui/custom_nodes/ComfyUI-Impact-Pack \
    && git clone --depth 1 https://github.com/ltdrdata/ComfyUI-Impact-Subpack.git /comfyui/custom_nodes/ComfyUI-Impact-Subpack \
    && git clone --depth 1 https://github.com/Fannovel16/comfyui_controlnet_aux.git /comfyui/custom_nodes/comfyui_controlnet_aux \
    && uv pip install -r /comfyui/custom_nodes/ComfyUI-Impact-Pack/requirements.txt \
    && uv pip install -r /comfyui/custom_nodes/ComfyUI-Impact-Subpack/requirements.txt \
    && uv pip install ultralytics \
    && uv pip install -r /comfyui/custom_nodes/comfyui_controlnet_aux/requirements.txt \
    && uv pip install timm

# Bake the ADetailer detector models into the image. The worker does not
# link models/ultralytics from the network volume, and the detector node
# validates against the files present here, so they must ship in the image.
RUN mkdir -p /comfyui/models/ultralytics/bbox /comfyui/models/ultralytics/segm \
    && cd /comfyui/models/ultralytics/bbox \
    && curl -fsSL -O https://huggingface.co/Bingsu/adetailer/resolve/main/face_yolov8n.pt \
    && curl -fsSL -O https://huggingface.co/Bingsu/adetailer/resolve/main/face_yolov8s.pt \
    && curl -fsSL -O https://huggingface.co/Bingsu/adetailer/resolve/main/face_yolov8m.pt \
    && curl -fsSL -O https://huggingface.co/Bingsu/adetailer/resolve/main/hand_yolov8n.pt \
    && curl -fsSL -O https://huggingface.co/Bingsu/adetailer/resolve/main/hand_yolov8s.pt \
    && cd /comfyui/models/ultralytics/segm \
    && curl -fsSL -O https://huggingface.co/Bingsu/adetailer/resolve/main/person_yolov8n-seg.pt \
    && curl -fsSL -O https://huggingface.co/Bingsu/adetailer/resolve/main/person_yolov8s-seg.pt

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
