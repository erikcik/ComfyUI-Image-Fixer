# Full workflow: actual CUDA execution ↔ browser SightEngine results

**Date: 24 December 2026 · six same-day original/output browser pairs.** No API key was used for this comparison; each original and output file was uploaded to [SightEngine's public AI-generated-image detector](https://sightengine.com/detect-ai-generated-images) in a browser, and the displayed result was saved as PNG without editing percentages or bars.

## Honest headline

**The full Image-Fixer graph ran end-to-end through refinement → face detailer → postprocess on CUDA. It did not make all six images “not AI.”**

| Input (same original JPEG → complete workflow JPEG) | Original GenAI displayed | Final full-workflow GenAI displayed | Change | Main verdict flipped? |
|---|---:|---:|---:|:---:|
| Aurora dome | **89%** | **96%** | **+7 points** | No — both Likely AI-generated |
| Carpathian night train | **97%** | **96%** | −1 point | No |
| Macro iris | **95%** | **82%** | **−13 points** | No |
| Milky Way over salt flat | **95%** | **91%** | −4 points | No |
| Seoul alley | **96%** | **98%** | +2 points | No |
| Fjord fisherman | **93%** | **96%** | +3 points | No |
| **Mean of six displayed pairs** | **94.2%** | **93.2%** | **−1.0 point** | **0/6** |

**Three decreased, three increased. None of the six screenshots stopped saying “Likely AI-generated.”** This is evidence of a content-sensitive score shift on this test set, **not proof of a universal detector bypass** or a guaranteed smaller score. The **original/complete-graph** results here are new measurements on 24 December 2026. They should not be combined with the prior postprocess-only results of 22 December 2026.

<img src="screenshots/02-macro-after-full-workflow.png" width="1280" alt="The actual public SightEngine browser result after the entire refinement/face-detailer/postprocess graph: Macro 82%, Likely AI-generated">

**Macro is the largest exactly documented reduction:** **95% → 82%**, 13 points. The same panel still says **Likely AI-generated**. Do not crop a zero from another model row, use a differently submitted Draw/Graph variant, or call this screenshot zero AI detection.

### All six pairs — original screenshots

Click each **original** / **full graph** panel. Percentage values and generator categories in the captures have **not** been retouched.

| Example | Original panel | New whole-workflow panel |
|---|---|---|
| Macro iris<br>**95% → 82%** | [before](screenshots/01-macro-before.png) | [after 82% — still Likely AI-generated](screenshots/02-macro-after-full-workflow.png) |
| Milky Way<br>95% → 91% | [before](screenshots/03-milkyway-before.png) | [after 91%](screenshots/04-milkyway-after-full-workflow.png) |
| Aurora dome<br>89% → 96% | [before](screenshots/05-aurora-before.png) | [after 96%](screenshots/06-aurora-after-full-workflow.png) |
| Carpathian train<br>97% → 96% | [before](screenshots/07-train-before.png) | [after 96%](screenshots/08-train-after-full-workflow.png) |
| Seoul alley<br>96% → 98% | [before](screenshots/09-seoul-before.png) | [after 98%](screenshots/10-seoul-after-full-workflow.png) |
| Fjord fisherman<br>93% → 96% | [before](screenshots/11-fisherman-before.png) | [after 96%; its separate face-manipulation panel is 0%](screenshots/12-fisherman-after-full-workflow.png) |

**Face-manipulation is a separate displayed signal.** For the fjord fisherman it read **28% before → 0% after**, while the main GenAI verdict still said Likely AI-generated with **93% → 96%**. This does not erase or invert the main GenAI verdict, and it does not establish any watermark or authorship guarantee.

## Exact processing and host boundary

| Item | What happened |
|---|---|
| Shipped UI graph | **`workflows/Image-Fixer-v2.0.json`**, unchanged 51-node editable graph, before retrieval of final Save Image **621**. |
| Executed prompt | 48 API entries from that exported graph. The released [`workflows/Image-Fixer-v2.0-api.json`](../../workflows/Image-Fixer-v2.0-api.json) was used directly for the first and second complete six-image API batch. It keeps **synthetic camera EXIF disabled (`node 617: apply_exif_o = false`)**. |
| Pipeline | Qwen refinement + canny guidance, face targeting/refinement, postprocess (Fourier ref, Gaussian fraction `0.02`, camera/JPEG and non-semantic options at their current graph values), final Save Image. It is not a manually approximated demonstration of just Stage 2. |
| GPU host — completed | **RunPod RTX PRO 6000 CUDA**, booting `v0.38.1` ComfyUI with the documented model/node provisioning script rather than declaring a browser mock-up as model execution. Auto-started node registry check served all production-required node types. |
| GPU host — blocked | Colab allocation first tried through the same production `up` route, in configured **G4/A100/L4** order. G4 and endpoint attempts gave **Service Unavailable**, after about 900 seconds. Colab usage showed **305.12 units, 0 active assignments**. It was not enough of a test to claim Colab execution. The [Colab attempt record](../full-workflow-colab-20261224/README.md) stays separate. |
| Batch timing | Six uniformly executed release lines ran with documented timings of **7–14 s/image** (with warm model weights; not a cost/performance promise across hosts). The first preliminary six-image pipeline batch also completed. This is not an average of repeated timed samples. |
| Session termination | The pod was explicitly terminated after the second six-image run and downloads. The reported printer total for that session: **about US$0.37** across boot, model availability, 10 recorded helper runs and idle; this does not include unsuccessful Colab allocation wait time. |
| Sampling seeds | **`--seed 1`** is the production runner's request seed. It produces **Qwen `35526954892228`** and **face-detailer `66379815072828`** seed inputs, recorded identically across the six saved original execution histories. **Postprocess seed `1358385268`** is its supplied graph value. Therefore `--seed 1` is NOT a promise that every stochastic component is quantized to seed 1 or that unchanged workflow graph parameters equal old `-clean` UI defaults. |
| Downloads / pixels | Six JPEGs retain original **1248×832** dimensions. `outputs/aurora-final-save-image.png` is the previously retrieved **raw final Save Image 621 file** corresponding to the aurora test. Five final release JPEGs are safely checked by the runner as **metadata clean** before being uploaded to the detector. No detector-bar raster is used in place of the actual file.

### Perceptual cost / comparison caution

Mean structural similarity against the same original JPEG q95 is **0.475** (range **0.381–0.523**), computed with `skimage.metrics.structural_similarity` at equal resolution/channel 3 data range 1. This is visible pixel change, not a zero-impact metadata cleanup. These numbers are for original JPEG → final q95 full workflow as actually uploaded to the browser, not the pure original generated PNG to intermediate route.

### History limitation, not concealed

The first batch of six ComfyUI histories was saved under `preliminary-history/` after the initial EXIF-off aurora test and the intermediate EXIF-on export for the other five. Those files show complete `prompt`, `status.completed`, image-producing node references (615/621), and actual seeds.

The later **uniform `apply_exif_o=false` six-file batch** completed and downloaded successfully before the GPU was shut down. Its server-side history archive was not separately downloaded before termination; no fake prompt IDs/history entries exist for it here. The release batch was explicitly submitted with the same 48-entry [`workflows/Image-Fixer-v2.0-api.json`](../../workflows/Image-Fixer-v2.0-api.json), changing only the input names and sampling seeds; each request completed through final Save Image 621 at the original dimensions. The browser detector screenshots above are from the exact final release JPEGs that are also included here, not a historical image substituted for the later EXIF-off run.

**The second EXIF-off batch's history archive was not separately saved**; no such history is fabricated. It would be wrong to call this a single-snapshot production benchmark or a null-alternative causal claim: these are before/after checks of real processing on one specified stack. For a watermark pipeline one must independently test signatures rather than call them removed because a GenAI endpoint moved.
