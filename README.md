# ComfyUI Image Fixer

**My complete image-finishing workflow for ComfyUI: low-denoise image repair, a separate face detailer, and a configurable postprocess stage.** The actual workflow JSON is here—open it, inspect it, change it, run it.

I built and use this as **Image-Fixer v2.0 in Upfit**. This repository extracts the workflow and its two custom node packs from my private Upfit marketing pipeline so other people can use them without my application, cloud accounts, or API keys.

<a id="real-result"></a>
<img src="assets/readme/sightengine-full-workflow-before-after.jpg" width="100%" alt="Actual SightEngine browser result for macro: original 95% then refined/facial-detail/postprocess output 82%, both still Likely AI-generated. Original browser PNGs are linked in the evidence table.">

**Complete graph executed, not just postprocess:** in the macro example, the actual whole-graph final JPEG went **95% → 82% in SightEngine's browser demo**, still **“Likely AI-generated” on both**. Six complete-workflow pairs averaged **94.2% → 93.2%**; three scores decreased, three increased, **0/6 main verdicts changed**. The earlier postprocess-only mean was **94.2% → 94.2%**. These are different measured pipelines.

**Original SightEngine captures:** [Before at 95%](evidence/full-workflow-sightengine-20261224/screenshots/01-macro-before.png) · [After at 82%](evidence/full-workflow-sightengine-20261224/screenshots/02-macro-after-full-workflow.png)

[Open the raw workflow](#get-the-workflow) · [Setup + models](INSTALL.md) · **[Full graph: original browser screenshots + images](evidence/full-workflow-sightengine-20261224/README.md)**

This is an editable refinement/finishing pipeline, **not a guaranteed AI-detector bypass**. Use only images you have rights to use.

[![Get the workflow](https://img.shields.io/badge/Get_the_raw_workflow-Image--Fixer--v2.0.json-1670ff)](#get-the-workflow)
[![Setup guide](https://img.shields.io/badge/Setup_&_models-Exact_versions-222)](INSTALL.md)
[![Actual measured full graph: 0/6 main verdicts flipped](https://img.shields.io/badge/Full_graph-0%2F6_main_verdicts_flipped-333)](#sightengine-what-actually-happened)

---

## Why this is useful

Most image workflows stop at generation. This one is a **deliberate finishing pass**, already assembled and wired up rather than a collection of disconnected nodes:

- **Local image refinement:** a Qwen-Image pass guided by a canny map keeps the composition under your control; **0.10 global denoise** changes the image rather than making a new one.
- **A separate face detailer:** masks faces and applies adaptive denoise with a different model, instead of making the whole image sharper or changing facial detail indiscriminately.
- **Structured postprocess controls:** Fourier processing, explicit Gaussian-noise settings, camera/JPEG simulation, and a non-semantic optimization stage are nodes with visible values—not a black-box filter.
- **Fewer repeated decisions:** sensible defaults, and explicit denoise floor/ceiling and strength controls when you want to change them.
- **Both a usable graph and an automatable one:** edit the 51-node graph in ComfyUI; use the API JSON if you already run ComfyUI headlessly. There is also a small standalone postprocess-only graph.

**Its practical benefit is that these local refinement and finishing stages are already assembled and editable.** It is not a new generation model or a detector-removal guarantee. **Use only material you have rights to use.**

The other benefit is **control, reproducibility, and a concrete starting point**. You decide which stages help your image; you are not obliged to enable every processing option.

### What is actually included

| File | Use it for |
|---|---|
| **[`workflows/Image-Fixer-v2.0.json`](workflows/Image-Fixer-v2.0.json)** | **The raw, editable ComfyUI graph. This is the main download.** Copy the two included node packs into your own `ComfyUI/custom_nodes/`, install the dependencies/models, then load this file in ComfyUI. |
| [`workflows/Image-Fixer-v2.0-api.json`](workflows/Image-Fixer-v2.0-api.json) | The exported ComfyUI API prompt corresponding to the workflow, for a headless `/prompt`-style setup. Pick your own input and output nodes rather than using the sample files. |
| [`workflows/Postprocess-Standalone.json`](workflows/Postprocess-Standalone.json) | Only the **standard postprocess**—no image models or face detailer. Bundled node names, same explicit standard values, synthetic EXIF **off**, a neutral `input.png` filename. |
| [`Comfyui-ImageFixer/`](Comfyui-ImageFixer/) | Exact face detailer / model swap and adaptive-denoise nodes, bundled here because a registry search won't install them. |
| [`Comfyui-ImageFixer-Postprocess/`](Comfyui-ImageFixer-Postprocess/) | The camera, Fourier, noise, texture and non-semantic postprocessing nodes and their source code. |

**The full graph JSON is byte-for-byte identical to the one I use.** Its API version retains the same graph values except synthetic camera EXIF is off; the compact standalone export similarly targets only the finishing postprocess nodes. These are source files, not a downloadable model: ComfyUI, several third-party nodes and the [models](INSTALL.md) are separate downloads. No Upfit account or service is involved.

## Get the workflow

1. **[Download/clone this repository](https://github.com/erikcik/ComfyUI-Image-Fixer).** You need the raw JSON *and* the `custom_nodes/` directories.
2. Follow **[INSTALL.md](INSTALL.md)** for the exact tested node versions, model paths, and install script. Budget roughly **29 GB** of model downloads.
3. In ComfyUI, use **Workflow → Open** and choose `workflows/Image-Fixer-v2.0.json`.
4. Select a local image with the **Load Image** node; optionally review the postprocess camera/noise settings and the disabled synthetic EXIF toggle.
5. Queue the workflow, then save the final processed image—not the comparison preview—with the final **Save Image** node. Leave your browser tab/server alone until it finishes.
6. Save the processed file as a JPEG with your image editor/export tool if you don't want the graph, prompt history or other ComfyUI fields embedded in its PNG. Alternatively clear metadata in your normal export step.

**Use images you have permission to use.** Don't feed it customer/private images on somebody else's cloud GPU without permission. Run a small test first.

<details>
<summary><strong>Which settings should I change first?</strong></summary>

- For a gentler refinement, reduce the global denoise from its current **0.10**, then re-check faces and fine detail.
- For the face pass, check the **adaptive denoise minimum/maximum**, not only a global “quality” value.
- To keep things minimal, disable the **Postprocess** node or load the **standalone postprocess graph** instead. Use the output comparison nodes to see whether the postprocess is actually helping.
- Prefer a small explicit seed list for repeatability when comparing presets; do not repeatedly change seeds and report only your favourite outcome.

Small inputs can show visible grain or artifacts. For source-image-to-video work, start from your **original still**, not an already processed copy, so you don't compound the grain through two passes.

</details>

## How the full graph fits together

| Stage | What's wired in | Why / what it gives you |
|---|---|---|
| **1. Composition-guided refinement** | Qwen-Image 2512, Lightning, Qwen canny ControlNet and a **0.10 denoise** sampling pass | Refines from an existing composition instead of discarding it for a fresh generated layout. |
| **2. Face detailer** | Face detection/MediaPipe, a SAM fallback, resolution-assisted denoise selection, Z-Image-Turbo and an Impact-compatible detailer | A distinct masked path for faces rather than changing the whole image by the same amount. |
| **3. Postprocess** | Camera simulation (Bayer/demosaic, JPEG, sensor/reading noise), spectral processing, configurable Gaussian noise, and an optional non-semantic optimizer | Exposes finishing and robustness-test knobs as editable nodes. It changes pixels visibly; it does not certify authorship. |

Full exact versions and model links are in **[INSTALL.md](INSTALL.md)**. The core image-refinement stack needs a substantial GPU. I use large VRAM NVIDIA CUDA/Linux; this isn't a lightweight iPhone or Mac filter.

---

## SightEngine: what actually happened

<a id="sightengine-what-actually-happened"></a>

The graph has now actually been executed **end-to-end on CUDA** for all six originals. The main measurement is **[the 24 December complete workflow browser comparison](evidence/full-workflow-sightengine-20261224/README.md)** (RunPod RTX PRO 6000; Colab GPU allocation was refused). The **public browser demo**, no detector API key, scored the original JPEG and actual final JPEG as follows.

| Test image | Original browser | **Complete workflow browser** | Change | Verdict changed? |
|---|---:|---:|---:|:---:|
| Macro iris | 95% | **82%** | **−13** | **No** |
| Milky Way salt flat | 95% | 91% | −4 | No |
| Carpathian train | 97% | 96% | −1 | No |
| Seoul alley | 96% | 98% | +2 | No |
| Aurora dome | 89% | 96% | +7 | No |
| Fjord fisherman | 93% | 96% | +3 | No |
| **Mean of displayed scores** | **94.2%** | **93.2%** | **−1.0** | **0/6 changed** |

All 12 same-day capture PNGs plus the exact six final JPEGs and source hashes are **[in the full-workflow case note](evidence/full-workflow-sightengine-20261224/README.md)**. No universal bypass: three decreased, three increased. Mean SSIM against the original JPEGs is **0.475**—it visibly changes pixels. Preliminary full-graph execution histories are retained; the later uniform EXIF-off batch's history archive was not saved before shutting the pod down, and that missing archive is disclosed.

<details>
<summary><strong>Keep the older postprocess-only result separate</strong></summary>

Earlier, on **22 December 2026**, I tested **six Nano Banana 3 images through only the standalone postprocess branch on Colab L4**. These are not the complete-graph execution above and their mean not being overall decreased cannot be used to claim no reduction was achievable by the complete refinement/refinement pass. This record shows the **keyed API `type.ai_generated`** result (`94.2% → 94.2%`, **0/6 verdict changes**).

Scores are the `type.ai_generated` field returned by the **logged-in SightEngine API** against that service as it stood that day. Lower numbers were not necessarily desirable: the interesting observation is that several went *up*. The public demo panel and the logged-in dashboard panel were captured separately from the JSON response record; those screenshot images read the same percentages.

| Test image | Before | After postprocess | Change | Verdict changed? | Original panels |
|---|---:|---:|---:|:---:|---|
| Aurora dome | 89% | **95%** | +6 points | **No—both AI** | [before](evidence/sightengine/screenshots/aurora-original.png) · [after](evidence/sightengine/screenshots/aurora-processed.png) |
| Carpathian night train | 97% | **96%** | −1 | **No** | [before](evidence/sightengine/screenshots/train-original.png) · [after](evidence/sightengine/screenshots/train-processed.png) |
| Macro eye | 95% | **91%** | −4 | **No** | [before](evidence/sightengine/screenshots/macro-original.png) · [after](evidence/sightengine/screenshots/macro-processed.png) |
| Milky Way salt flat | 95% | **91%** | −4 | **No** | [before](evidence/sightengine/screenshots/milkyway-original.png) · [after](evidence/sightengine/screenshots/milkyway-processed.png) |
| Seoul alley | 96% | **98%** | +2 | **No** | [before](evidence/sightengine/screenshots/seoul-original.png) · [after (API record)](evidence/sightengine/results.csv) |
| Fjord fisherman | 93% | **94%** | +1 | **No** | [API record](evidence/sightengine/results.csv) |
| **Mean across all six** | **94.2%** | **94.2%** | **0.0 points** | **0/6 changed** | [all original captures →](#all-original-captures) |

<a id="all-original-captures"></a>
### All original captures

Click any image to open its original full-resolution PNG—**no numbers edited, no detector bars recreated**.

- **Aurora dome:** [original 89%](evidence/sightengine/screenshots/aurora-original.png) → [processed 95%](evidence/sightengine/screenshots/aurora-processed.png)
- **Train:** [original 97%](evidence/sightengine/screenshots/train-original.png) → [processed 96%](evidence/sightengine/screenshots/train-processed.png)
- **Macro eye:** [original 95%](evidence/sightengine/screenshots/macro-original.png) → [processed 91%](evidence/sightengine/screenshots/macro-processed.png)
- **Salt flat:** [original 95%](evidence/sightengine/screenshots/milkyway-original.png) → [processed 91%](evidence/sightengine/screenshots/milkyway-processed.png)
- **Seoul alley original, 96%:** [full model panel](evidence/sightengine/screenshots/seoul-original.png).
- **Macro dashboard original, 95% → processed, 91%:** [before](evidence/sightengine/screenshots/dash-macro-before.png) / [after](evidence/sightengine/screenshots/dash-macro-after.png).

The Seoul and fisherman after-readings were recorded via the keyed API rather than another captured panel. Their unedited values are retained in **[results.csv](evidence/sightengine/results.csv)** and **[full API responses](evidence/sightengine/api.json)**; they are not presented as screenshots that don't exist. Processing is not guaranteed to decrease detection scores, nor did it flip a verdict here. See **[the evidence protocol](evidence/sightengine/README.md)**.

</details>

### The complete workflow ran, while Colab allocation failed

- Full graph 48 execution entries on RunPod RTX PRO 6000; you can compare the executed JSON directly to `workflows/Image-Fixer-v2.0-api.json`. Colab allocation (G4/A100/L4) received `Service Unavailable`; the [attempt is labelled as blocked](evidence/full-workflow-colab-20261224/README.md).
- The warm six-line release execution timings printed **7–14 seconds each** on the same complete image graph—not instant on a fresh GPU stack, and no per-minute promise across hosts.
- No prediction should be made about models beyond this six-subject same-day browser comparison. Detailed model bars and errors are in the original captures, not paraphrased away from the original captures.
- The **fish face-manipulation display was 28% before → 0% after** while overall GenAI was **93% → 96% still Likely AI-generated**. That separate detail score is documented without treating it as removal of the source's synthetic-photo origin.

**Download the real six final JPEGs, view all 12 browser captures and read the limits:** **[Complete Image-Fixer execution → SightEngine browser evidence](evidence/full-workflow-sightengine-20261224/README.md)**.

---

## Not a claim that pixels are “real”

- **Educational / technical use only.** No affiliation with, endorsement by, or partnership with SightEngine is implied. The named services just received uploads in an ordinary test.
- **Pixel processing isn't provenance removal.** A real **C2PA / Content Credentials signature isn't “in the noise”** and this isn't a general C2PA removal tool. Check the exported file yourself, not just the interface names.
- **Synthetic EXIF is not honest camera capture.** The postprocess pack contains a synthetic camera EXIF option inherited from its upstream processor. It is not, and shouldn't be read as, provenance. For a metadata-clean export, disable it / clear metadata in the exporter.
- **No universal detector bypass.** The whole-graph comparison averaged **94.2% → 93.2%**, with three GUI readings increasing and all six main verdicts staying Likely AI-generated. Six same-day pairs on one generator/preset/GPU stack are not a universal outcome, especially after declared refinement changes pixel statistics visibly.
- **It changes image pixels.** That's the nature of the workflow, not something hidden by its name. Keep your original and re-check output texture and faces before using it.
- **Don't mislabel human/machine authorship.** Use generated-media labels that your audience or platform require; this code doesn't resolve the disclosure question.

## Attribution / licensing

This is not a ground-up claim to all of ComfyUI or the third-party nodes. The source incorporates the **“Image-Detection-Bypass-Utility”** postprocessing engine (`PurinNyova`), including a non-semantic adaptation credited in code to the **UnMarker** paper ([Kassis & Hengartner, IEEE S&P 2025, DOI 10.1109/SP61157.2025.00005](https://arxiv.org/abs/2405.08363)); the bundled AGPL license and credits stay with their files. My graph-level innovation is how these stages, model-swap face detailing and safety controls are assembled as **Image-Fixer v2.0**.

See **[ATTRIBUTION.md](ATTRIBUTION.md)** for the originating source, required third-party licenses/models, and what is my addition versus reuse. Repository licenses: AGPL-3.0 for the postprocess source, MIT for the remaining repository contribution. If you fork/reuse a model, respect its license separately.

I'm publishing this because the assembled graph saved me a lot of image-finishing work. Use it, edit it, compare original and output honestly, and **tell me what you change to make it gentler and better**.

**Eray — [website](https://www.eraybaydemir.com) · [GitHub](https://github.com/erikcik).**
