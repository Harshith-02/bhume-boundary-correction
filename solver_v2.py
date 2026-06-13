from bhume import load, write_predictions
from shapely.affinity import translate

village = load("data/vadnerbhairav")

MEDIAN_DX = -4.398283970716875
MEDIAN_DY = 11.35060110874474

M_PER_DEG = 111320

preds = village.plots.copy()

def confidence_from_area(row):

    recorded = row["recorded_area_sqm"]
    mapped = row["map_area_sqm"]

    if recorded <= 0:
        return 0.30

    ratio = mapped / recorded

    diff = abs(ratio - 1.0)

    conf = max(0.2, 1.0 - diff)

    return min(conf, 0.95)

preds["geometry"] = preds.geometry.apply(
    lambda g: translate(
        g,
        xoff=MEDIAN_DX / M_PER_DEG,
        yoff=MEDIAN_DY / M_PER_DEG
    )
)

preds["confidence"] = preds.apply(
    confidence_from_area,
    axis=1
)

preds["status"] = preds["confidence"].apply(
    lambda c: "corrected" if c >= 0.50 else "flagged"
)

preds["method_note"] = (
    "global shift + area consistency confidence"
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
    "predictions_v2.geojson",
    preds
)

print("saved predictions_v2.geojson")
print(preds["status"].value_counts())