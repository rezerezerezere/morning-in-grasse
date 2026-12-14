# Morning in Grasse: DIY perfume recipe entry.
import os
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "recipe.txt")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
text = open(src).read().strip()
for note in ["orange", "bergamot", "rose", "jasmine", "lychee", "patchouli", "vetiver", "vanilla", "musk"]:
    assert note in text.lower(), f"missing public note: {note}"
open(os.path.join(out, "recipe.txt"), "w").write(text + "\n")
print(text)
