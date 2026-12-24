# Install Image-Fixer v2.0

This is the complete ComfyUI workflow—not a browser effect. For the full graph I use **Ubuntu with a large NVIDIA CUDA GPU**. Colab Pro+ on an L4 successfully ran the **postprocess-only** evaluation in my test. A bare Mac install is not the intended way to run the full graph.

## What you need

- Python 3, Git, and ComfyUI with Python dependencies installed.
- About **29 GB** for the models, plus room for temporary/cache files.
- GPU memory sufficient for Qwen-Image 2512 and Z-Image-Turbo GGUF inference; expect a substantial NVIDIA CUDA card. If you're short of VRAM, the standalone postprocess graph is what you want, but its non-semantic optimizer still uses PyTorch/LPIPS.
- For a remote GPU, Linux CUDA is the tested route (GPU availability varies). Do not publicly expose a ComfyUI server.

## Fast Linux path

Clone ComfyUI and this repository next to your ComfyUI directory. `COMFY_ROOT` must contain `main.py`.

```bash
git clone https://github.com/erikcik/ComfyUI-Image-Fixer.git
export COMFY_ROOT=/path/to/ComfyUI
python /path/to/ComfyUI-Image-Fixer/scripts/install.py --comfy-root "$COMFY_ROOT" --requirements
# after starting ComfyUI, audit its node registry:
python /path/to/ComfyUI-Image-Fixer/scripts/install.py --comfy-root "$COMFY_ROOT" --check-only
```

The install command only copies the two bundled packages and clones external nodes at exact commits below; `--requirements` also installs conventional Python requirements (omit it if you manage them yourself). The check command asks the local API for required node types. This helper does **not** launch ComfyUI, install a PyTorch build, replace your virtualenv, or download the models.

Install the CUDA PyTorch build appropriate to your GPU *before* requirements. The tested cloud boot used `runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404` and system packages `libgl1`, `libglib2.0-0`, `git`, plus an accelerated download client for models. Do **not** run unconstrained third-party requirements over your CUDA torch installation: keep your chosen `torch`, `torchvision` and `torchaudio` version pinned with `PIP_CONSTRAINT` or install requirements manually.

Start ComfyUI. To avoid putting the entire prompt and workflow data in every output PNG:

```bash
python "$COMFY_ROOT/main.py" --disable-metadata
# If your server does not already expose external model files only locally:
# python "$COMFY_ROOT/main.py" --listen 127.0.0.1 --disable-metadata
```

A remote listening server needs access controls that restrict who can execute workflows. Never expose `--listen 0.0.0.0` and your image collection to an untrusted network without an authenticated reverse proxy.

### Models

```bash
# Optional: for a private Hugging Face session / throttled public downloads.
# export HF_TOKEN=hf_your_personal_token
python /path/to/ComfyUI-Image-Fixer/scripts/models.py --comfy-root "$COMFY_ROOT" --check-only
```

On Linux the tested names and paths are:

| Exact filename under `$COMFY_ROOT/models/` | Download source |
|---|---|
| `diffusion_models/qwen-image-2512-Q4_K_M.gguf` | [unsloth/Qwen-Image-2512-GGUF](https://huggingface.co/unsloth/Qwen-Image-2512-GGUF) |
| `clip/Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf` | [unsloth/Qwen2.5-VL-7B-Instruct-GGUF](https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF) |
| `vae/qwen_image_vae.safetensors` | [Comfy-Org/Qwen-Image_ComfyUI](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI) |
| `model_patches/qwen_image_canny_diffsynth_controlnet.safetensors` | [Comfy-Org/Qwen-Image-DiffSynth-ControlNets](https://huggingface.co/Comfy-Org/Qwen-Image-DiffSynth-ControlNets), `split_files/model_patches/` |
| `loras/Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors` | [lightx2v/Qwen-Image-2512-Lightning](https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning) |
| `diffusion_models/z_image_turbo-Q4_K_M.gguf` | [jayn7/Z-Image-Turbo-GGUF](https://huggingface.co/jayn7/Z-Image-Turbo-GGUF) |
| `clip/Qwen_3_4b-imatrix-IQ4_XS.gguf` | [worstplayer/Z-Image_Qwen_3_4b_text_encoder_GGUF](https://huggingface.co/worstplayer/Z-Image_Qwen_3_4b_text_encoder_GGUF) |
| `vae/ae.safetensors` | [Comfy-Org/z_image_turbo](https://huggingface.co/Comfy-Org/z_image_turbo) |
| `ultralytics/bbox/yolov8n-face.pt` | [Bingsu/adetailer](https://huggingface.co/Bingsu/adetailer), file `face_yolov8n.pt`, renamed locally |
| `sams/sam_vit_b_01ec64.pth` | [Meta Segment Anything](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth) |

Replace `--check-only` with `--download` to acquire those large files over HTTPS. Model licences remain with their individual model cards.

### Exact external node versions

These commits pin the stack I tested on **2026-09-30**. A newer ComfyUI frontend may behave differently.

| Package | Commit |
|---|---|
| `ComfyUI` (tested server version) | `v0.38.1` |
| `ComfyUI-GGUF` | `6ea2651e7df66d7585f6ffee804b20e92fb38b8a` |
| `rgthree-comfy` | `449c58fcdd612f7733e54c51f6758ead63fa180b` |
| `ComfyUI-Impact-Pack` | `429d0159ad429e64d2b3916e6e7be9c22d025c3c` |
| `ComfyUI-Impact-Subpack` | `50c7b71a6a224734cc9b21963c6d1926816a97f1` |
| `comfyui_controlnet_aux` | `0cd290477128d42cdc3e76a826a402d866e8c684` |
| `ComfyUI-KJNodes` | `d3cfe21625e5170126ce06fbfcfe1d88108688c3` |
| `ComfyUI-Inpaint-CropAndStitch` | `8584b08d851762965df898b421a39075fc5357ae` |
| `RES4LYF` | `3d1d69da69ee47f7647d59e1bd0967e472fccc41` |
| `masquerade-nodes-comfyui` | `432cb4d146a391b387a0cd25ace824328b5b61cf` |

The frontend embedded in the editable graph reports `1.36.13` / `LG`. Newer releases could change that schema; retain the raw UI export instead of regenerating it especially for exact reproductions.

### Colab / rented GPU

The exact tested stack uses a Linux CUDA GPU. My measured postprocess test was on a Colab **L4**; use your own persistent model storage, access only images you can lawfully upload, and stop/unassign any rented GPU once finished. GPU-type availability—and memory for the full refinement graph—is not guaranteed.

## Open and run

1. Load **`workflows/Image-Fixer-v2.0.json`** via ComfyUI's **Workflow → Open**.
2. Change the sample file in the `Load Image` node.
3. Choose what you actually want from the graph. Don't turn on all optional branches just because they're shipped.
4. Queue the workflow. At flow end, save the **final processed image**, not intermediate debugger preview/comparison results.
5. Save a metadata-clean JPEG when required; or rerun through `SaveImage` with `--disable-metadata` and remove EXIF/XMP/IPTC from the respective PNG. `Postprocess-Standalone` is exported with **synthetic `apply_exif_o = false`**; don't turn it on for real-camera provenance claims, because these are synthetic tags.
6. Don't overwrite your original. Fine grain, mouths, hands, and screen-edge artifacts need an actual eye check.

## Failure first aid

- **Missing node / red node:** run `install.py --check-only --comfy-root "$COMFY_ROOT"`; compare missing names against `scripts/nodes.json`. `Comfyui-ImageFixer` is bundled and must be **copied, not symlinked**.
- **Model loader asks for a filename:** use the paths exactly as listed above, not a convenient models root. Some nodes look under `model_patches/` and `ultralytics/bbox/`.
- **`pyqt5` install fails on headless Linux:** can omit that desktop requirement for the processing computation; don't install a desktop GUI on your server just to satisfy a filename in the inherited package list.
- **`sam2` build fails or CUDA torch gets downgraded:** handle dependency stacks explicitly. PyTorch needs the build that matches your compute stack; don't `pip install -r requirements.txt` from every custom node in sequence unconstrained.
- **CUDA out of memory:** close other GPU processes and try the standalone postprocess or smaller model/VRAM strategy. Do not merely retry the biggest full graph until it magically works.
- **Can't find expected API endpoints:** `/object_info` is what the installer checks, not the visual node browser. ComfyUI must be running and serve that endpoint.

Exact reproducibility also needs repeated random `seeds` held fixed and a pinned dataset; save your API JSON externally after editing. This repo concerns a sourced workflow, not generated-output ownership. Models have their own licences; inspect them before redistribution.
