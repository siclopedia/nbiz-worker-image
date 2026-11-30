# NBtool worker image (thin): the official worker-comfyui base plus ONLY the
# Python dependencies of the custom nodes NBtool uses. The node code itself
# is NOT baked in: it lives on the member's network volume under
# custom_nodes/ and is linked in at container start by link_volume_nodes.sh.
# The base image is pinned to the same version the manual uses (5.10.0-base),
# so ComfyUI and torch are identical to the plain endpoint.
FROM runpod/worker-comfyui:5.10.0-base

# unzip: used at container start to extract custom_nodes.zip from the volume.
RUN apt-get update && apt-get install -y unzip \
    && apt-get clean -y && rm -rf /var/lib/apt/lists/*

# Install the Python dependencies of the two custom node packs NBtool uses.
# The repos are cloned only to read their requirements.txt, then deleted:
# the node code stays out of the image.
# - ComfyUI-Impact-Pack (ADtailer): segment-anything, scikit-image, ...
#   (ultralytics is NOT in its requirements.txt, so install it explicitly)
# - comfyui_controlnet_aux (preprocessors): onnxruntime-gpu, mediapipe, ...
#   (timm is needed by the MiDaS depth preprocessor, so install it too)
RUN git clone --depth 1 https://github.com/ltdrdata/ComfyUI-Impact-Pack.git /tmp/impact-pack \
    && git clone --depth 1 https://github.com/Fannovel16/comfyui_controlnet_aux.git /tmp/controlnet-aux \
    && uv pip install -r /tmp/impact-pack/requirements.txt \
    && uv pip install ultralytics \
    && uv pip install -r /tmp/controlnet-aux/requirements.txt \
    && uv pip install timm \
    && rm -rf /tmp/impact-pack /tmp/controlnet-aux

# Build-time smoke test: temporarily put the real node code in place and start
# ComfyUI once (CPU) so a broken dependency fails HERE, not on a live worker.
RUN git clone --depth 1 https://github.com/ltdrdata/ComfyUI-Impact-Pack.git /comfyui/custom_nodes/ComfyUI-Impact-Pack \
    && git clone --depth 1 https://github.com/Fannovel16/comfyui_controlnet_aux.git /comfyui/custom_nodes/comfyui_controlnet_aux \
    && cd /comfyui && timeout 300 python main.py --quick-test-for-ci --cpu \
    && rm -rf /comfyui/custom_nodes/ComfyUI-Impact-Pack /comfyui/custom_nodes/comfyui_controlnet_aux

# Link the volume's custom nodes at container start, then run the stock start.sh.
COPY link_volume_nodes.sh /usr/local/bin/link_volume_nodes.sh
RUN chmod +x /usr/local/bin/link_volume_nodes.sh
ENTRYPOINT ["/usr/local/bin/link_volume_nodes.sh"]
