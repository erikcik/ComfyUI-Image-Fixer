# Comfyui-ImageFixer-Postprocess

Stage-2 post-processing nodes for the Image-Fixer v2.0 workflow.

Copy this folder into `ComfyUI/custom_nodes/Comfyui-ImageFixer-Postprocess` (copy, don't symlink) and
restart ComfyUI. Python deps: `pip install -r requirements.txt`.

| Node | Purpose |
|---|---|
| `Image-Fixer-Postprocess` | Full post-processing chain (noise, CLAHE, Fourier, LUT, GLCM/LBP, EXIF). Takes `Cam_Opt` + `NS_Opt`. |
| `Image-Fixer-CameraOptions` | Camera simulation / JPEG cycles / vignette / chromatic aberration / noise settings → `CAM_OPT`. |
| `Image-Fixer-NSOptions` | Non-semantic optimisation settings → `NS_OPT`. |

