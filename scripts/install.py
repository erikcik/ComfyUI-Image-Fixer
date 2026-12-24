#!/usr/bin/env python3
"""Copy source node packs / install dependencies. See INSTALL.md first.

No ComfyUI server is launched. Reuse your chosen CUDA virtualenv; use --check-only
against the running server to audit node availability.
"""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
PACKS = [
    ("ComfyUI-GGUF", "city96/ComfyUI-GGUF", "6ea2651e7df66d7585f6ffee804b20e92fb38b8a"),
    ("rgthree-comfy", "rgthree/rgthree-comfy", "449c58fcdd612f7733e54c51f6758ead63fa180b"),
    ("ComfyUI-Impact-Pack", "ltdrdata/ComfyUI-Impact-Pack", "429d0159ad429e64d2b3916e6e7be9c22d025c3c"),
    ("ComfyUI-Impact-Subpack", "ltdrdata/ComfyUI-Impact-Subpack", "50c7b71a6a224734cc9b21963c6d1926816a97f1"),
    ("comfyui_controlnet_aux", "Fannovel16/comfyui_controlnet_aux", "0cd290477128d42cdc3e76a826a402d866e8c684"),
    ("ComfyUI-KJNodes", "kijai/ComfyUI-KJNodes", "d3cfe21625e5170126ce06fbfcfe1d88108688c3"),
    ("ComfyUI-Inpaint-CropAndStitch", "lquesada/ComfyUI-Inpaint-CropAndStitch", "8584b08d851762965df898b421a39075fc5357ae"),
    ("RES4LYF", "ClownsharkBatwing/RES4LYF", "3d1d69da69ee47f7647d59e1bd0967e472fccc41"),
    ("masquerade-nodes-comfyui", "BadCafeCode/masquerade-nodes-comfyui", "432cb4d146a391b387a0cd25ace824328b5b61cf"),
]
CRITICAL = {
    "SEGSDetailerModelSwap", "Image-Fixer-AdaptiveDenoise", "Image-Fixer-Postprocess",
    "Image-Fixer-CameraOptions", "Image-Fixer-NSOptions", "UnetLoaderGGUF",
    "CLIPLoaderGGUF", "QwenImageDiffsynthControlnet", "ModelPatchLoader",
    "UltralyticsDetectorProvider", "SAMLoader", "BboxDetectorCombined_v2",
    "MediaPipe-FaceMeshPreprocessor", "MediaPipeFaceMeshToSEGS", "ImpactSimpleDetectorSEGS",
    "SEGSPaste", "InpaintCropImproved", "ImageResizeKJv2", "Power Lora Loader (rgthree)",
}


def check():
    import json
    try:
        installed = set(json.loads(urllib.request.urlopen("http://127.0.0.1:8188/object_info", timeout=15).read()))
    except Exception as e:
        raise SystemExit(f"Start ComfyUI on localhost:8188 for this check: {e}")
    print("Missing:", sorted(CRITICAL - installed) or "none — all required node types were served")
    print("Exact sampler/scheduler combination also requires RES4LYF. Inspect the API prompt in INSTALL.md.")


def main():
    import json
    import sys
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--comfy-root", required=True, type=Path)
    p.add_argument("--requirements", action="store_true", help="Install non-GUI requirements into the current Python (choose/pin PyTorch first)")
    p.add_argument("--check-only", action="store_true")
    ns = p.parse_args()
    comfy = ns.comfy_root.expanduser().resolve()
    if not (comfy / "main.py").is_file():
        raise SystemExit("COMFY_ROOT must contain ComfyUI/main.py")
    if ns.check_only:
        return check()
    if not (ROOT / "workflows/Image-Fixer-v2.0.json").is_file():
        raise SystemExit("Clone the entire repository, both workflows/ and custom_nodes/")
    target = comfy / "custom_nodes"
    target.mkdir(parents=True, exist_ok=True)
    for name in ("Comfyui-ImageFixer", "Comfyui-ImageFixer-Postprocess"):
        dest = target / name
        if dest.exists():
            print("KEEP existing:", dest)
        else:
            shutil.copytree(ROOT / name, dest)
            print("COPY", dest)
    for name, repo, sha in PACKS:
        dest = target / name
        if dest.exists():
            print("KEEP existing:", dest, "tested:", sha)
            continue
        subprocess.run(["git", "clone", "--filter=blob:none", "--no-checkout", f"https://github.com/{repo}.git", str(dest)], check=True)
        subprocess.run(["git", "-C", str(dest), "fetch", "--depth=1", "origin", sha], check=True)
        subprocess.run(["git", "-C", str(dest), "checkout", "--detach", "FETCH_HEAD"], check=True)

    (ROOT / "scripts/nodes.json").write_text(json.dumps({"required_critical": sorted(CRITICAL), "note": "Query /object_info on the running server; exact RES4LYF sampler/scheduler is additionally required by the API graph."}, indent=2) + "\n")
    if ns.requirements:
        skip = re.compile(r"sam2|^torch|extra-index|pyqt5", re.I)
        for req in sorted(target.glob("*/requirements.txt")):
            entries = [line for line in req.read_text().splitlines() if line.strip() and not skip.search(line)]
            if entries:
                subprocess.run([sys.executable, "-m", "pip", "install"] + entries, check=True)
        subprocess.run([sys.executable, "-m", "pip", "install", "gguf"], check=True)
    print("Install complete. Review licenses/models, boot with --disable-metadata, then scripts/install.py --check-only.")


if __name__ == "__main__":
    main()
