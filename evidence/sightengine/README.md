# SightEngine evidence—no cleaned-up benchmark numbers

These screenshots are the originals captured on **22 December 2026**. Most come from the public demo; the macro eye has a logged-in-dashboard before/after capture as well. The JSON keeps the original `type.ai_generated` values from responses to a checked free-tier account. It does not contain credentials.

## Test content and processing

- Six generated images, all created for this evaluation using **`google/gemini-nano-banana-3`**: aurora dome, night train, macro eye, Milky Way, Seoul alley, fjord fisherman. These are a distinct evaluation set here, not “the universal effectiveness of the tool”. Available original captures are listed below.
- Files sent to the API were converted from generated PNGs to JPEG q95 on both sides before submission. Full-graph output-only synthetic EXIF was not claimed as camera provenance; the exact measured pipeline was the **standalone postprocess branch**.
- Processing: **Image-Fixer v2.0 standalone postprocess**, standard postprocess values (Gaussian-noise fraction **0.02**; Fourier ref mode; camera simulation including JPEG cycles at q80–90; non-semantic optimisation 500 steps). Seeds were fixed for the run, but the supplied demo image uses a random initial seed in UI JSON. Regenerate with a fixed seed before reproducing; check the source config, not just the file names.
- The external node packs ship pinned at versions last boot-tested **2026-09-30**. The measured postprocess outputs were generated on **Colab L4**, and not claimed as an exhaustive full-model pass on every test file.
- This is the older product postprocess branch observation, distinct from the separate benchmark project. The **actual full refinement/face/postprocess graph** was subsequently executed on CUDA on 24 December. Its current same-day browser record is **[whole workflow: mean 94.2% → 93.2%, main verdicts unchanged](../full-workflow-sightengine-20261224/README.md)**; macro **95% → 82%**, still Likely AI-generated. These six postprocess-only keyed API observations are not overwritten.
- Score column meaning is the raw `type.ai_generated` JSON response (same service where dashboard label “Likely AI-generated” was visible). Values transcribed from captured JSON: `results.csv`, API fields retained in `api.json`, screenshots are bitmaps, hash list `SHA256SUMS`.

## Capture names

| File in `screenshots/` | Contents |
|---|---|
| `aurora-original.png` | Aurora dome original; SightEngine 89%. |
| `aurora-processed.png` | Same file after standalone postprocess; 95%. |
| `train-original.png` | Carpathian train original; 97%. |
| `train-processed.png` | Same file after; 96%. |
| `macro-original.png`, `macro-processed.png` | Public demo panels, 95% before and 91% after. |
| `milkyway-original.png`, `milkyway-processed.png` | Public demo panels, 95% before and 91% after. |
| `seoul-original.png` | Public demo panel, 96% for the original Seoul alley. |
| `dash-macro-before.png`, `dash-macro-after.png` | An additional dashboard view of the same macro input before (95%) / after (91%). |
| `fisherman-original.png` | Fjord original; SightEngine 93%. |

The Seoul alley after-reading (98%) and fisherman after-reading (94%) have raw API responses without making up screenshots. The same captured macro comparison is available twice (demo and logged-in dashboard). The numeric comparison is specifically the same file (or source/converted version) on before and after submits. A missing after screenshot means "no screenshot", not a positive decrease.

## Full photo results

| Test | Before | After | Change |
|---|---:|---:|---:|
| Aurora dome | .89 | .95 | +.06 |
| Carpathian train | .97 | .96 | −.01 |
| Macro eye | .95 | .91 | −.04 |
| Milky Way | .95 | .91 | −.04 |
| Seoul alley | .96 | .98 | +.02 |
| Fjord fisherman | .93 | .94 | +.01 |
| **Mean** | **.941667** | **.941667** | **0** |

All six output counts stayed the same classification on that day. “**0/6 verdicts flipped**” is the truthful headline—not “creates undetectable synthetic media”. Mean change is zero to six decimals under this table.

Repeat measurement may change the response as the service updates, but I don't treat minor service drift as consistent universal evidence. These aren't statistical confidence intervals or a targeting-every-detector study; they're literal observations of one day and one family of synthetic photos.

## Reproduction

- Use only your own SightEngine account/API credentials.
- Submit `media` as multipart to `https://api.sightengine.com/1.0/check.json`, with `api_user`, `api_secret`, `models=genai`.
- Read the `type.ai_generated` float in a successful response. Keep the full response and capture its rendered panel separately when screenshotting is your goal.
- Do not put production credentials in code, a screenshot, or a docs example. Do not assume a public page is a private reproduction service.
- Disable `apply_exif_o` in this exported workflow; otherwise compare an explicitly matched clean-output reference separately from the fabricated-camera-EXIF source.

Checksum files cover all delivered PNGs and current raw workflow exports; image files are identical to their original captured copies—the “before/after” score values appear inside them as they did at upload/test time.
