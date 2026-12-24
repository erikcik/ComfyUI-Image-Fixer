#!/usr/bin/env python3
"""List or download the exact model files named by the full graph (~29GB).

Reading each linked model card/license first is your responsibility.
No weights are bundled here and no advertised download verification is implied.
"""
import argparse
import os
from pathlib import Path
import shutil
import urllib.request
from urllib.parse import urlparse

MODELS = {
    "diffusion_models/qwen-image-2512-Q4_K_M.gguf": "https://huggingface.co/unsloth/Qwen-Image-2512-GGUF/resolve/main/qwen-image-2512-Q4_K_M.gguf",
    "clip/Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf": "https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/resolve/main/Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf",
    "vae/qwen_image_vae.safetensors": "https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/resolve/main/split_files/vae/qwen_image_vae.safetensors",
    "model_patches/qwen_image_canny_diffsynth_controlnet.safetensors": "https://huggingface.co/Comfy-Org/Qwen-Image-DiffSynth-ControlNets/resolve/main/split_files/model_patches/qwen_image_canny_diffsynth_controlnet.safetensors",
    "loras/Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors": "https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning/resolve/main/Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors",
    "diffusion_models/z_image_turbo-Q4_K_M.gguf": "https://huggingface.co/jayn7/Z-Image-Turbo-GGUF/resolve/main/z_image_turbo-Q4_K_M.gguf",
    "clip/Qwen_3_4b-imatrix-IQ4_XS.gguf": "https://huggingface.co/worstplayer/Z-Image_Qwen_3_4b_text_encoder_GGUF/resolve/main/Qwen_3_4b-imatrix-IQ4_XS.gguf",
    "vae/ae.safetensors": "https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/vae/ae.safetensors",
    "ultralytics/bbox/yolov8n-face.pt": "https://huggingface.co/Bingsu/adetailer/resolve/main/face_yolov8n.pt",
    "sams/sam_vit_b_01ec64.pth": "https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth",
}


def download(root, relative, url):
    assert urlparse(url).scheme == "https", url
    dest = root / relative
    dest.parent.mkdir(parents=True, exist_ok=True)
    headers = {"User-Agent": "ComfyUI-Image-Fixer-model-fetch/1.0"}
    if os.environ.get("HF_TOKEN"):
        headers["Authorization"] = f'Bearer {os.environ["HF_TOKEN"]}'
    req = urllib.request.Request(url, headers=headers)
    part = dest.with_suffix(dest.suffix + ".part")
    if part.exists():
        raise SystemExit(f"Remove/review old partial file first: {part}")
    print(f"Downloading {relative}", flush=True)
    # urllib redirects public model downloads to the provider's HTTPS artifact URLs.
    with urllib.request.urlopen(req, timeout=120) as response, part.open("wb") as out:
        if getattr(response, "status", 200) != 200:
            raise SystemExit(f"Download rejected: {relative} HTTP {response.status}")
        shutil.copyfileobj(response, out, 1024 * 1024)
    if os.environ.get("HF_TOKEN"):
        headers.pop("Authorization")  # never export the credential to named-file logs
    part.replace(dest)
    print(f"Saved {dest}", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--comfy-root", required=True, type=Path)
    p.add_argument("--download", action="store_true")
    args = p.parse_args()
    root = args.comfy_root.expanduser().resolve() / "models"
    missing = [rel for rel in MODELS if not (root / rel).is_file()]
    for rel in sorted(MODELS):
        print(("OK     " if rel not in missing else "MISS   "), rel)
    if not missing:
        return
    if not args.download:
        print("\nRead model licenses, get a substantial CUDA/Linux setup, then rerun --download.")
        raise SystemExit(1)
    for rel in sorted(missing):
        download(root, rel, MODELS[rel])


if __name__ == "__main__":
    main()
