# Handoff: where this project stands

Updated 2026-12-26. For visitors who want to follow the project, check it or remake the pictures. The characters belong to Eoin Colfer and his publishers, not to us: see [who owns what](NOTICE.md).

## Finished so far
Seven characters, all as they appear in book 1, and Juliet in book 3 as well. Each has a reference sheet, a page showing which words from the books went into the pictures, and recipes.

| Character | Sheets | Height | Recipes |
|---|---|---|---|
| [Artemis Fowl](characters/AF-001-artemis-fowl-ii/README.md), twelve | Reference sheet | 146 cm, our estimate | 27 |
| [Holly Short](characters/AF-002-holly-short/README.md) | Reference sheet, face sheet, equipment from every side | 91.44 cm, from the books | 111 |
| [Butler](characters/AF-003-domovoi-butler/README.md) | Reference sheet, weapons | 208 cm, our choice | 27 |
| [Foaly](characters/AF-004-foaly/README.md) | Reference sheet | About 130 cm, **not final** | 34 |
| [Mulch Diggums](characters/AF-005-mulch-diggums/README.md) | Reference sheet | 91 cm to the top of his hair, our choice | 33 |
| [Julius Root](characters/AF-006-julius-root/README.md) | Reference sheet, two uniforms | About 97 cm, our choice | 22 |
| [Juliet Butler](characters/AF-007-juliet-butler/README.md) | Reference sheets for book 1 and book 3 | 168 cm, our choice | 41 |

There is also a [height comparison sheet](characters/line-ups/references/height-comparison-sheet-v3.png).

## Paused and planned
Picture making is paused for the moment. Next in line are scenes with Holly from book 1. More views of Root, Artemis at other ages and more characters may follow. There are no dates.

## How a character is made
1. **Read the books.** Everything found about the character in the novels is collected with its place in the book. Where the books disagree or say nothing, that is written down too. The film is not used.
2. **Try several faces**, choose one and lock it. After that nobody redraws the face; other views are made from it.
3. **Clothes and equipment**, one at a time.
4. **Views and expressions**, then sharpening. Letters, badges and page layout are drawn by ordinary code, not by AI.
5. **Check every quote** on a sheet against the novels before it is finished.

A person decides every face and every finished picture. AI tools make the pictures and help with the reading and the code.

## What we learned
- A fixed seed does not keep a face the same. A reference picture does.
- Edit a picture at most twice in a row. After that skin and faces drift.
- Describe only what should be there. Naming something you do not want tends to add it.
- Make small exact changes, such as eye colour, freckles or badges, in code.
- Sharpening can rub out freckles, so take the skin from the unsharpened picture.
- For scenes, paint the empty place first, then add the character and describe that place's light.
- To show equipment from a new side, photograph a simple 3D model with the right measurements and use that as the guide.

## Remaking the pictures
Start with the [recipe guide](recipes/README.md). You need an NVIDIA card with 16 GB, ComfyUI and about 17 GB of model files for the main steps.

Please know before you begin:
- Seven recipes were made a second time on our own computer and matched exactly. Five of those were for looks we have since replaced. The rest have not been repeated.
- Nobody has told us of trying this on another computer yet. Small differences are normal.
- Some steps are cut and paste work by our scripts. Only Foaly's face and one view of his body have an automatic plan for that.
- The main picture model, Qwen-Image-2.1, is licensed for research or evaluation only. Read its licence, and those in `recipes/models.json`, before you use them.

## If you find a mistake
The character pages give the book, chapter and place for each quote. The codes, such as `AF-B1 11/2`, count paragraphs in our own ebook copies, so other editions may differ. If a picture disagrees with the books, please tell us the book and chapter, but do not post long passages from the novels.
