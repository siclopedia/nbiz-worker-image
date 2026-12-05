import json, time, urllib.request, sys

need = ["UltralyticsDetectorProvider", "FaceDetailer",
        "OpenposePreprocessor", "MiDaS-DepthMapPreprocessor",
        "CannyEdgePreprocessor", "LineArtPreprocessor",
        "AttentionCouplePPM", "LatentToMaskBB",
        "InpaintCropImproved", "InpaintStitchImproved"]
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
        need_models = ["bbox/face_yolov8m.pt", "bbox/Eyeful_v2-Paired.pt",
                       "bbox/Eyeful_v2-Individual.pt"]
        missing_models = [m for m in need_models if m not in models]
        if missing_models:
            print("DETECTOR MODELS MISSING:", missing_models, models)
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
