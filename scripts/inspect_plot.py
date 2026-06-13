import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from bhume import load, patch_for_plot
from bhume.geo import open_imagery
from PIL import Image

village = load("data/vadnerbhairav")

plot_number = village.plots.index[0]

with open_imagery(village.imagery_path) as src:
    patch = patch_for_plot(
        src,
        village.plot(plot_number),
        pad_m=50
    )

img = Image.fromarray(patch.image)
img.save("plot0.png")

print("Plot:", plot_number)
print("Shape:", patch.image.shape)
print("Saved plot0.png")