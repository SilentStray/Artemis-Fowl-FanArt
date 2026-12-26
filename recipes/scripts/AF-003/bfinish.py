from common import multi
P=("Edit this photograph of a very large Eurasian bodyguard aged forty. Keep his face shape, jaw, cheekbones, eye shape, eyebrows, full lips, ears, skin color, expression, head position, shaved head, black suit, white shirt, dark tie, background and light the same. Make only these changes: "
"his irises become a very deep midnight navy blue, so dark they look almost black at first glance, the same in both eyes, natural and not glowing; his nose becomes slightly narrower, with a slimmer bridge and slimmer nostrils; his neck becomes thicker and stronger; "
"his skin gets natural photographic texture with visible pores, fine forehead and eye lines of a weathered man of forty and small imperfections, no scars; his scalp is cleanly shaved and smooth. Realistic sharp documentary portrait photograph.")
for k in(35,50,65): multi(f"m1-{k}",P,[f"trial/butler-mix-{k}.png"],84035)
