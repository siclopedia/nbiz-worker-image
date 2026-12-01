import os, urllib.request

BASE = "https://huggingface.co/Bingsu/adetailer/resolve/main/"
FILES = [
    ("bbox", "face_yolov8n.pt"), ("bbox", "face_yolov8s.pt"),
    ("bbox", "face_yolov8m.pt"), ("bbox", "hand_yolov8n.pt"),
    ("bbox", "hand_yolov8s.pt"), ("segm", "person_yolov8n-seg.pt"),
    ("segm", "person_yolov8s-seg.pt"),
]
for sub, name in FILES:
    dest = f"/comfyui/models/ultralytics/{sub}/{name}"
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    urllib.request.urlretrieve(BASE + name, dest)
    print("fetched", dest, os.path.getsize(dest))

# OpenPose annotator weights for comfyui_controlnet_aux. Without these in
# the image, the first preprocessor run downloads ~380 MB inside the
# worker and the job takes minutes longer.
ANN = "https://huggingface.co/lllyasviel/Annotators/resolve/main/"
for name in ("body_pose_model.pth", "hand_pose_model.pth", "facenet.pth"):
    dest = ("/comfyui/custom_nodes/comfyui_controlnet_aux/ckpts/"
            "lllyasviel/Annotators/" + name)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    urllib.request.urlretrieve(ANN + name, dest)
    print("fetched", dest, os.path.getsize(dest))
