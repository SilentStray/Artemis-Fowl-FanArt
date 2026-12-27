# How to remake our pictures

The recipes behind the current approved Artemis, Holly, Butler, Foaly, Mulch, Root and Juliet pictures: the exact prompt, seed, settings, models and starting pictures. Drafts, rejected options and replaced versions are not here (D-057).

| File | What it is |
|---|---|
| `AF-001.json` to `AF-007.json` | Recipes for Artemis (27), Holly (111), Butler (27), Foaly (34), Mulch (33), Root (22) and Juliet (41) |
| `layout.json` | For Foaly: where each starting picture goes and which scripts to run, in order |
| `models.json` | Each model file, its fingerprint (SHA-256), where to download it and its licence |
| `kit/`, `kit.txt` | The 100 starting pictures and their fingerprints |
| `recipe.py` | Lists, checks and remakes recipes |
| `scripts/` | Our own cut, paste, tidy-up and sheet-layout scripts |

## You need
- An NVIDIA card with 16 GB of memory (we used an RTX 4060 Ti) and Python 3.11 or newer.
- ComfyUI 0.43.0. Our copy uses PyTorch 2.14.1+cu130 and starts with `--fast fp16_accumulation --use-sage-attention --reserve-vram 1`. One custom node is needed, for the sharpening steps only: [SeedVR2](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler).
- The model files in `models.json`, in ComfyUI's usual folders. All final pictures are made with the three Qwen-Image-2.1 files (about 17 GB): the diffusion model, the `qwen3vl_8b` text encoder and the VAE. The sharpening steps use the two SeedVR2 files. The other five, from Civitai, only gave design ideas for Holly's uniform, helmet and wings. Their pages have their own terms, and some of that site is for adults only.
- The 100 starting pictures in `kit/`, which are included. They come from our own computer-made pictures and simple 3D guides, except for a few style guides for Holly's face, suit and wings: those are pictures, or crops from design sheets, the owner made with ChatGPT.
- For `assemble`: the Python packages `opencv-python`, `numpy`, `scipy` and `Pillow`, and Windows' Arial font.

## Steps
1. In the main folder, make `studio.local.json` containing `{"comfyui_root": "path to your ComfyUI folder"}`.
2. Start ComfyUI.
3. `py -3 recipes/recipe.py check` compares your model files with ours.
4. `py -3 recipes/recipe.py show AF-002/hx5-wry` prints the prompt, the settings and every step it needs.
5. `py -3 recipes/recipe.py make AF-002/hx5-wry` makes it, plus any earlier steps, and says IDENTICAL or DIFFERENT. With only `AF-002` it makes all of Holly's.
6. `py -3 recipes/recipe.py assemble AF-004` then does the cutting, pasting and layout, and compares the result with the approved pictures. It covers Foaly's face and the finished side view of his body.

Results go in `local-assets/recipe-kit/remade/` and `work/`. Nothing approved is overwritten.

## What to expect
On 2026-12-25, on the original computer:
- We remade seven of these recipes and all seven matched pixel for pixel: `AF-001/v4-body-front`, three recipes for Holly's earlier look that are no longer here, `AF-003/x1-alert`, and two for Foaly's earlier face that are no longer here either. The other recipes have not been repeated.

On 2026-12-26 we ran `assemble` for Foaly in a clean folder, starting from our original recipe results. His newest face and the side view of his body came out pixel for pixel the same as the approved pictures. The recipes added that day (Holly's newest look, Foaly, Artemis's new face and suit, Mulch, Root and Juliet) have not been repeated.

Nobody has tried this on another computer yet.

A different graphics card, driver, PyTorch or start-up options can change small details. That is normal, and the same seed does not promise the same face: compare against the approved picture.

## Holly's face (D-127)
Recipe `AF-002/hb-light-2` makes it in one step, from two starting pictures: her earlier face and a style picture the owner made with ChatGPT. The head views (`hv5-*`) and expressions (`hx5-*`) are then made from her face. The approved picture to compare with is `holly-debut-v5-face.png` in her folder.

Her face sheet uses `hv5-*` and `hx5-*`, plus clearer worried, surprised and wry faces (`hx6-*`) and a three-quarter back view with her pointed ear (`hv7-tqb-b1`). `up-*` sharpens them. `scripts/AF-002/hollyface.py` then takes hair, eyes and suit from the sharpened pictures and the skin from the originals, because sharpening rubs out her freckles. It also makes the freckles stronger where they came out faint, and puts the right suit on the surprised picture. `scripts/reference-sheets/facesheet.py` lays out the sheet.

## Artemis's face and suit
His face joins three pictures: the face of `AF-001/al-2-2`, the hair of `am-soft-wide-2` and the eye colour of `am-full-thin-1` (`scripts/AF-001/artmix.py`). His suit joins the suit of `as-3-1` with the shoes of `as-2-2` (`suithead.py`, then `suitshoes.py`). Both results are included as starting pictures, so the head views and expressions (`a5-*`, `a6-*`) and body views (`sv-*`, `sw-*`) can be made straight away. `artemishead.py` sets the new head on the body views.

## Foaly
`AF-004/fm-1a-1` and `fn-a-1` make his newest face, `foaly-debut-v4-face.png`. They start from his earlier face and from two pictures cropped from a design sheet made with ChatGPT, one for the face and one for the shirt; both are included. Then run `scripts/AF-004/foalyslim.py`, which slims the jaw a little, and `foalyfinal.py`, which puts the exact horns, hat and horse ears back and lays hair over the human ear. `assemble` runs both for you.

His head views (`v4-*`, `v5-*`), expressions (`x4-*`) and body views (`b6-*`, `b7-*`) follow from that face; `up2-body-*` sharpens the body views. `foalypatch.py` covers a human ear in the three-quarter back view, `foalypocket.py` puts the pens in the shirt pocket of the side view, and `foalymirror.py` flips the left head view to make the right one. `foalystrip.py` sets the five body views side by side.

## Mulch
His head is `AF-005/mk-ear-2-2` and his body `mk-body-2-1`; `scripts/AF-005/mulchhead.py` puts the two together, and the result is included as a starting picture. The other views (`mz-*`) and the sharpening steps (`up-*`) follow from those. Last, `mulchviews.py` makes his head smaller and his body narrower. That gives the size on his sheet, so the recipes on their own show him broader.

## Root
His uniforms are `AF-006/r11-b-2` (command) and `r11-c-1` (field). `scripts/AF-006/rootacorn.py` draws the gold acorns on them. The head and body views (`rs-*`) start from the finished command uniform; `rootviews.py` and `rootarm.py` then add the exact acorns and arm badge and soften the red of his angry face. His face and first uniform ideas are included as starting pictures.

## Juliet
`AF-007/j2-4` is made from words alone, `j3-1` turns it into her approved face, and everything else follows from those. Her book 3 look is `jr-thread-2`, with the views in `j5-*` and `j6-*`; two of them also use a close-up of the jade ring, cropped from that picture and included as a starting picture. `scripts/AF-007/juliet3strip.py` sets the five body views side by side.

## What is not one click
- **Gnommish letters.** The badge, name tag and fuel tank use letter shapes from the alphabet printed in the books. We do not include that page. `scripts/AF-002/hgnom.py` shows which part of the page each letter comes from; you need a scan of your own copy at `%TEMP%/af/gnom/b1-0.jpg`. Without it, copy the finished lettering from the approved pictures.
- **Holly's sheets, uniform, helmet, wings and gun** have their recipes here, but no `assemble` plan yet. The scripts in `scripts/AF-002/` show how the finished pictures were put together from them: `uniform_final.py`, `helmfinal.py`, `hollyheads.py` (sets her new head behind the approved collar) and the `*sheet.py` files. A few in-between pictures, such as the body views behind her reference sheet, were made with her earlier uniform and are not included.
- **The reference sheets and height sheet** are laid out by `scripts/reference-sheets/`, from the approved pictures.
- **Artemis, Butler, Mulch, Root and Juliet** have no `assemble` plan. The scripts in `scripts/AF-001/`, `AF-003/`, `AF-005/`, `AF-006/` and `AF-007/` show how their pictures were put together, and those directly in `scripts/` are from Artemis's earlier face, with private folder names replaced by `REPO` and `COMFYUI`. They are a record, not a finished program.

Final file fingerprints are in each character's `face-manifest.json`.

The code, prompts and settings are under the [MIT License](../LICENSE). The pictures and characters are not: see [NOTICE](../NOTICE.md). Models keep their own licences: see [DEPENDENCIES](../DEPENDENCIES.md).
