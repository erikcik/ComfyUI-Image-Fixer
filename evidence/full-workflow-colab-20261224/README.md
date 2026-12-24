# Colab allocation attempt → successful RunPod fallback (24 Dec 2026)

**Colab did not complete this full-workflow test.** Its GPU assignment refused before model setup or image processing. A real whole-workflow run was subsequently completed on **RunPod NVIDIA RTX PRO 6000**. [The separate completed-run case note includes all scores, browser pictures and outputs.](../full-workflow-sightengine-20261224/README.md)

## Attempted Colab route

I first used Upfit's actual full `imagefix.py up` route, not a guessed mock graph:

```sh
python3 -u imagefix.py up --provider colab --idle-min 30 --max-hours 3
```

The configured attempt order was G4 → A100 → L4. After approximately **900 seconds**, the last assignment error was `Service Unavailable` on `accelerator=L4`. An additional direct G4 assignment also refused at Google Colab's assignment endpoint. No processed file was created by this block.

At readback Colab reported **305.12 compute units**, **usage rate 0.00/hr**, **active assignments 0**. This is not a ComfyUI exception or an insufficient-credit explanation: it is a GPU allocation refusal with no completed session.

## Successful fallback

The same real provisioning script and source packs were started on RunPod. ComfyUI `v0.38.1` became ready in about **96 seconds**, and its node registry contained all 20 required node types used by the production launcher. The actual 48-entry exported prompt against the original 51-node graph ran refinement, face detailing, postprocessing and final Save Image 621.

Two complete six-image batches executed on the actual CUDA GPU, with the second using the release API JSON and EXIF disabled consistently. Final JPEGs downloaded to a separate local validation folder and these exact images went individually through **SightEngine's public browser detector**. Results and pictures **are published in this repository** at the completed-run link above. No inference is attributed to Colab.

- Warm subsequent-image timings printed by the runner were **7–14 seconds/image** (not fresh-boot throughput).
- Pod download and shutdown total shown by the production runner: **about US$0.37**, including boot/idle; not an empirical Colab-cost comparison; no new Colab runtime was charged for the failed attempt.
- `original-hashes.json` records the six same original JPEG q95 files selected before allocation.

This note preserves the blocker rather than implying that a later successful CUDA run proves the same host. Its data is only the attempted assignment and initial file hashes—not a claimed completed Colab benchmark.
