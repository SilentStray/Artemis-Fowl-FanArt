import importlib.util
import re
import struct
import tempfile
import unittest
import zlib
from pathlib import Path

spec = importlib.util.spec_from_file_location("recipe", Path(__file__).resolve().parents[1] / "recipe.py")
recipe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(recipe)


def png(text, value):
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 0, 0, 0, 0))
            + chunk(b"tEXt", text) + chunk(b"IDAT", zlib.compress(bytes([0, value]))) + chunk(b"IEND", b""))


class RecipeTests(unittest.TestCase):
    def test_pixels_ignore_text_but_not_the_picture(self):
        with tempfile.TemporaryDirectory() as d:
            a, b, c = (Path(d, n) for n in "abc")
            a.write_bytes(png(b"one", 5)); b.write_bytes(png(b"two", 5)); c.write_bytes(png(b"one", 6))
            self.assertEqual(recipe.pixels(a), recipe.pixels(b))
            self.assertNotEqual(recipe.pixels(a), recipe.pixels(c))

    def test_saved_recipes_are_complete(self):
        recipes, kit = recipe.load(), set((recipe.HERE / "kit.txt").read_text(encoding="utf-8").split())
        self.assertTrue(recipes)
        made = recipe.makers(recipes)
        models = {m["file"] for m in recipe.json.loads((recipe.HERE / "models.json").read_text(encoding="utf-8"))}
        for name, r in recipes.items():
            with self.subTest(name):
                self.assertTrue(r["outputs"])
                self.assertLessEqual({i for i in r["inputs"] if i not in made}, kit)
                self.assertLessEqual(set(r["models"]), models)
                images = {Path(n["inputs"]["image"]).stem for n in r["workflow"].values()
                          if n["class_type"].startswith("LoadImage")}
                self.assertEqual(images, {i[:24] for i in r["inputs"]})
                self.assertEqual(recipe.steps(name, recipes, made)[-1], name)

    def test_every_starting_picture_is_here_and_unchanged(self):
        for digest in (recipe.HERE / "kit.txt").read_text(encoding="utf-8").split():
            with self.subTest(digest[:24]):
                self.assertTrue(recipe.kit_file(digest).is_file())

    def test_assembly_plans_have_their_files_and_scripts(self):
        names = recipe.load()
        for character, plan in recipe.json.loads((recipe.HERE / "layout.json").read_text(encoding="utf-8")).items():
            self.assertTrue(any(n.startswith(character + "/") for n in names))
            for f in [*plan["files"].values(), *plan["approved"]]:
                self.assertTrue((recipe.ROOT / f).is_file(), f)
            for name, *_ in plan["scripts"]:
                self.assertTrue((recipe.HERE / "scripts" / character / name).is_file(), name)

    def test_no_private_paths(self):
        for p in recipe.HERE.rglob("*"):
            if p.suffix in (".py", ".json", ".md", ".txt") and p.name != Path(__file__).name:
                self.assertIsNone(re.search(r"(?<![A-Za-z])[A-Z]:[\\/]+(?!Windows)", p.read_text(encoding="utf-8")), p.name)


if __name__ == "__main__":
    unittest.main()
