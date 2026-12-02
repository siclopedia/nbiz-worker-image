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

# Eye detectors (Eyeful v2, Civitai model 178518). Distributed as ZIP, so
# download with a browser User-Agent and extract the .pt into bbox/.
import io, zipfile

EYES = [
    ("https://civitai.com/api/download/models/582143?fileId=497517",
     "Eyeful_v2-Paired.pt"),
    ("https://civitai.com/api/download/models/582139?fileId=497510",
     "Eyeful_v2-Individual.pt"),
]
for url, name in EYES:
    dest = f"/comfyui/models/ultralytics/bbox/{name}"
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as r:
        blob = r.read()
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        with z.open(name) as src, open(dest, "wb") as out:
            out.write(src.read())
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
