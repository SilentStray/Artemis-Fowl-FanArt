# How to remake our pictures

The recipes behind the current approved Artemis, Holly, Butler and Foaly pictures: the exact prompt, seed, settings, models and starting pictures. Drafts, rejected options and replaced versions are not here (D-057).

| File | What it is |
|---|---|
| `AF-001.json` to `AF-004.json` | Recipes for Artemis (38), Holly (88), Butler (27) and Foaly (34) |
| `layout.json` | For Foaly: where each starting picture goes and which scripts to run, in order |
| `models.json` | Each model file, its fingerprint (SHA-256), where to download it and its licence |
| `kit/`, `kit.txt` | The 81 starting pictures and their fingerprints |
| `recipe.py` | Lists, checks and remakes recipes |
| `scripts/` | Our own cut, paste, tidy-up and sheet-layout scripts |

## You need
- An NVIDIA card with 16 GB of memory (we used an RTX 4060 Ti) and Python 3.11 or newer.
- ComfyUI 0.43.0. Our copy uses PyTorch 2.14.1+cu130 and starts with `--fast fp16_accumulation --use-sage-attention --reserve-vram 1`. One custom node is needed, for the sharpening steps only: [SeedVR2](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler).
- The model files in `models.json`, in ComfyUI's usual folders. All final pictures are made with the three Qwen-Image-2.1 files (about 17 GB): the diffusion model, the `qwen3vl_8b` text encoder and the VAE. The sharpening steps use the two SeedVR2 files. The other five, from Civitai, only gave design ideas for Holly's uniform, helmet and wings. Their pages have their own terms, and some of that site is for adults only.
- The 81 starting pictures in `kit/`, which are included. They come from our own computer-made pictures and simple 3D guides, except for a few style guides for Holly's suit and wings: those are crops from design sheets the owner made with ChatGPT.
- For `assemble`: the Python packages `opencv-python`, `numpy`, `scipy` and `Pillow`, and Windows' Arial font.

## Steps
1. In the main folder, make `studio.local.json` containing `{"comfyui_root": "path to your ComfyUI folder"}`.
2. Start ComfyUI.
3. `py -3 recipes/recipe.py check` compares your model files with ours.
4. `py -3 recipes/recipe.py show AF-002/hx5-wry` prints the prompt, the settings and every step it needs.
5. `py -3 recipes/recipe.py make AF-002/hx5-wry` makes it, plus any earlier steps, and says IDENTICAL or DIFFERENT. With only `AF-002` it makes all of Holly's.
6. `py -3 recipes/recipe.py assemble AF-004` then does the cutting, pasting and layout, and compares the result with the approved pictures. It covers Foaly's face and face sheet.

Results go in `local-assets/recipe-kit/remade/` and `work/`. Nothing approved is overwritten.

## What to expect
On 2026-12-25, on the original computer:
- We remade seven of these recipes and all seven matched pixel for pixel: `AF-001/v4-body-front`, three recipes for Holly's earlier look that are no longer here, `AF-003/x1-alert`, `AF-004/f1-7` and `AF-004/x3-smug`. The other recipes have not been repeated.

On 2026-12-26 we ran `assemble` for Holly and Foaly in a clean folder, starting from our original recipe results. Holly's locked face, Foaly's face and his face sheet came out pixel for pixel the same as the approved pictures. The recipes added that day (Holly's newest look and Foaly's body) have not been repeated. Holly's part of that test was for her earlier face, which is no longer here.

Nobody has tried this on another computer yet.

A different graphics card, driver, PyTorch or start-up options can change small details. That is normal, and the same seed does not promise the same face: compare against the approved picture.

## Holly's face (D-127)
Her locked face is included as a starting picture, so every head view and expression (`hv5-*`, `hx5-*`) can be remade from it. The face itself cannot be remade from this kit: it was one blend of her earlier face with a style picture the owner supplied, and we do not include that picture because we do not know who made it. For the record, the blend used seed 101302, the same three Qwen-Image-2.1 files and this prompt:

> Edit the first photograph, changing only the woman's face and the hair on top of her head. Her face moves about a third of the way towards the woman of the second picture: fuller, wider lips with a soft clear outline, softly rounded cheeks and high cheekbones, a slightly broader rounded nose tip with a very slight crook at the bridge, almond-shaped hazel eyes with dark lashes, strong softly arched dark eyebrows, and many small dark freckles scattered over nose, cheeks, forehead and chin. She is a grown woman with a calm, confident, determined look. Her skin keeps exactly the rich dark brown tone of the first picture on face, ears and neck. Her hair: the sides and the back above the ears stay shaved very short in a clean fade, exactly as in the first picture; on top the auburn curls are clearly longer and fuller than in the first picture, about a finger's length, loose, springy and tousled, with a few curls falling onto the forehead. Long pointed ears, bare of jewellery. The straight front view, head position, size in the picture, olive green collar, soft light and plain light grey background stay exactly as in the first picture. Realistic photograph, sharp fine detail, natural skin with pores, no lettering.

## What is not one click
- **Gnommish letters.** The badge, name tag and fuel tank use letter shapes from the alphabet printed in the books. We do not include that page. `scripts/AF-002/hgnom.py` shows which part of the page each letter comes from; you need a scan of your own copy at `%TEMP%/af/gnom/b1-0.jpg`. Without it, copy the finished lettering from the approved pictures.
- **Holly's sheets, uniform, helmet, wings and gun** have their recipes here, but no `assemble` plan yet. The scripts in `scripts/AF-002/` show how the finished pictures were put together from them: `uniform_final.py`, `helmfinal.py`, `hollyheads.py` (sets her new head behind the approved collar) and the `*sheet.py` files. A few in-between pictures, such as the body views behind her reference sheet, were made with her earlier uniform and are not included.
- **The reference sheets and height sheet** are laid out by `scripts/reference-sheets/`, from the approved pictures.
- **Artemis and Butler** have no `assemble` plan. The scripts in `scripts/` and `scripts/AF-003/` show how their sheets were put together, with private folder names replaced by `REPO` and `COMFYUI`. They are a record, not a finished program.

Final file fingerprints are in each character's `face-manifest.json`.

The code, prompts and settings are under the [MIT License](../LICENSE). The pictures and characters are not: see [NOTICE](../NOTICE.md). Models keep their own licences: see [DEPENDENCIES](../DEPENDENCIES.md).
