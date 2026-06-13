from bhume import load, write_predictions
from shapely.affinity import translate
import geopandas as gpd

village = load("data/vadnerbhairav")

MEDIAN_DX = -4.398283970716875
MEDIAN_DY = 11.35060110874474

M_PER_DEG = 111320

preds = village.plots.copy()

preds["geometry"] = preds.geometry.apply(
    lambda g: translate(
        g,
        xoff=MEDIAN_DX / M_PER_DEG,
        yoff=MEDIAN_DY / M_PER_DEG
    )
)

preds["status"] = "corrected"

preds["confidence"] = 0.60

preds["method_note"] = (
    "global median shift from example truths"
)

preds = preds[
    [
        "plot_number",
        "status",
        "confidence",
        "method_note",
        "geometry"
    ]
]

write_predictions(
    "predictions_v1.geojson",
    preds
)

print("Saved predictions_v1.geojson")
print("Plots:", len(preds))