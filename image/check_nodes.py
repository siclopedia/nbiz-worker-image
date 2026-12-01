import json, time, urllib.request, sys

need = ["UltralyticsDetectorProvider", "FaceDetailer",
        "OpenposePreprocessor", "MiDaS-DepthMapPreprocessor",
        "CannyEdgePreprocessor", "LineArtPreprocessor"]
deadline = time.time() + 280
while time.time() < deadline:
    try:
        with urllib.request.urlopen("http://127.0.0.1:8188/object_info", timeout=10) as r:
            oi = json.load(r)
        missing = [n for n in need if n not in oi]
        if missing:
            print("MISSING NODES:", missing)
            sys.exit(1)
        models = oi["UltralyticsDetectorProvider"]["input"]["required"]["model_name"][0]
        if "bbox/face_yolov8m.pt" not in models:
            print("DETECTOR MODELS MISSING:", models)
            sys.exit(1)
        print("detector models present:", models)
        print("all required nodes present:", need)
        sys.exit(0)
    except SystemExit:
        raise
    except Exception:
        time.sleep(5)
print("ComfyUI did not come up in time")
sys.exit(1)
