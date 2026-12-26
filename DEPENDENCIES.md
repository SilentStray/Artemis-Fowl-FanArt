# Dependencies, models and licences

Checked 2026-12-23 on the owner's workstation. Licence identifiers for models come from their Hugging Face metadata unless noted. This is an engineering inventory, not legal advice.

## Studio code
Python 3.11+ standard library only (tested on 3.12.3 and, for the original 25 tests, 3.14). Tkinter ships with Python. There is nothing to `pip install`.

## Applications

| Tool | Version found | Use | Licence |
|---|---|---|---|
| ComfyUI portable | 0.43.0, Python 3.13, PyTorch 2.14.1+cu130 | Image generation | GPL-3.0 |
| Blender | 4.2.3 LTS (default), 4.0.2 | 3D | GPL-2.0-or-later |
| Ollama | installed; qwen3 4b/8b/14b, nomic-embed-text | Optional local text models; not used by the studio | MIT |
| AI-Toolkit (LoRA training) | **Not found** | Training | verify when located |

## Models

| Model | Installed | Licence | Decision |
|---|---|---|---|
| Krea 2 Turbo | yes | Krea 2 Community License (custom; commercial use reported as revenue-capped, read the text) | Default. Proven here, fits 16 GB, existing LoRA experience |
| krea2_style_reference LoRA | yes | Not established | Used for reference tests only; confirm terms |
| Qwen3-VL-4B, Qwen-Image VAE | yes | Apache-2.0 (upstream Qwen models) | Used by the Krea 2 graph |
| Qwen-Image-Edit | yes | Apache-2.0 | Best-licensed fallback for reference editing |
| Qwen-Image-2.1, with Qwen3-VL-8B encoder and VAE | yes | Qwen Research License: research or evaluation only, no commercial use | Used for the approved Artemis and Holly pictures. Settle public use first; see PUBLIC-RELEASE.md |
| Qwen-Image-Edit-2511, Lightning and Multiple-Angles LoRAs | yes | Apache-2.0 | Used in some tests |
| FLUX.1-dev, FLUX.2-dev | yes | Non-commercial | Not selected; FLUX.2 weights are 33 GB |
| SDXL base | yes | OpenRAIL++-M | Fallback; only InstantID control weights are installed |
| Community SDXL/SD1.5 checkpoints | yes | Vary, unverified | Not selected |
| SeedVR2 7B | yes | Apache-2.0 | Upscaling finals |
| Pixal3D multi-view, with DINOv3+NAF encoder and TRELLIS.2 VAEs | yes | MIT (repository tag) | Draft geometry. Owner approved the download |
| BiRefNet | yes | MIT | Background removal for photos or generated views |
| TRELLIS.2-4B, single-image Pixal3D | no | MIT | Not needed for now |

## Add-ons (LoRAs) and one extra checkpoint, 2026-12-26
All come from Civitai or Hugging Face. Fingerprints were compared with the published ones, and Civitai's virus and pickle scans passed for its files (V67 was installed earlier). Civitai's per-model commercial terms were not all confirmed; read each page before any public use. V67 is in use for empty places; the others are **installed, not yet judged**.

| Add-on | Works with | SHA-256 starts | Source |
|---|---|---|---|
| V67 lighting | Krea 2 | 49ee5b5ea8df988a | Civitai |
| AnyAngle | Qwen Image 2.1 | e4d7a0d44a45ed62 | huggingface.co/lilylilith/QI_2.1_AnyAngle |
| Krea 2 Identity Edit V2 r128 | Krea 2 with Krea2Edit nodes | 2082515f1eb66532 | huggingface.co/conradlocke/krea2-identity-edit (credit required, non-commercial) |
| explore dungeon | Krea 2 | 08ebb1f88c52bfb4 | civitai.com/models/2977801 |
| zjourney | Krea 2 | 5685942a68782e4a | Civitai version 3094755 |
| BadWolf Anthro Realism v0.3 | Krea 2 | c93bd95dbf30a8c9 | civitai.com/models/2916825 |
| Image Blend Fusion | Qwen Image 2.1 | 5c6ffed9b9cb5eb3 | civitai.com/models/2548669 |
| 35mm Film Texture | Qwen Image 2.1 | b94be18fa55f8389 | civitai.com/models/3010645 |
| Cinematic Dark Lighting | Krea 2 | 12a014c4d392ae5b | civitai.com/models/2477155 |
| Illustro v3 (checkpoint) | is SD 1.5 | c926abdd10564ea8 | civitai.com/models/96101 |
| Envy Elf 01 | SD 1.5 | 09c75363dc5786c1 | civitai.com/models/86942 |
| Elf, Lineage 2 Revolution | SD 1.5 | e8666cefaa035cc6 | civitai.com/models/221126 |
| Technological armorMix | SD 1.5 | 35ada65e5a38cb9d | civitai.com/models/99897 |
| TechNeco Style v1.1 | SD 1.5 | feaaca3bb15eaf99 | civitai.com/models/55150 |
| Tech Noir | SD 1.5 | 49ffae8e703fc31d | civitai.com/models/351734 |
| Techno Digitalis v2 | FLUX.1-dev | 84f123a2836365d1 | civitai.com/models/1206198 |
| Techwear inspired aesthetic | Pony (SDXL) | ed6dc2db89104043 | civitai.com/models/1027187 |
| Techwear | Illustrious (SDXL) | bd358f7e68d0deeb | civitai.com/models/1970388 |

An add-on only works with the model family it was made for. The SD 1.5, Pony, Illustrious and FLUX ones cannot be used with Qwen Image 2.1 or Krea 2, so they can give design ideas but not our final characters.

## ComfyUI nodes
**Krea2Edit v2.0.0** (github.com/lbouaraba/comfyui-krea2edit, commit 13ef60f, Apache-2.0) was added on 2026-12-26 after its code was read in full: no network access, no commands run, no extra packages. Needed only for Identity Edit.

The studio graphs use only nodes shipped with ComfyUI. Installed custom packs are not required. Of those, `ComfyUI-H3-NativeAudioLock`, `ComfyUI-MiniMaxH3_LatentUpscaler` and `SolarRenderer` have no licence file.

## Image-to-3D download options (looked up 2026-12-23)
Files named by ComfyUI's own bundled workflows, from the `Comfy-Org` repositories on Hugging Face. Both models are MIT.

| Option | Main model | Encoder and VAEs | Subtotal |
|---|---|---|---|
| Pixal3D multi-view (recommended) | 5.58 GB int8 | 3.27 GB | 8.85 GB |
| TRELLIS.2 single image | 5.25 GB int8 | 3.26 GB | 8.51 GB |
| Bundled single-image workflow (Pixal3D + TRELLIS.2) | 10.83 GB | 3.27 GB | 14.10 GB, plus MoGe-2 |

The bundled workflows also load BiRefNet for background removal. Multi-view views may instead be supplied with alpha or on black. The first option and BiRefNet were downloaded from `Comfy-Org/Pixal3D` at `18e1dedea229` and `Comfy-Org/BiRefNet` at `884af709e9b7`; all five files matched their published SHA-256.
