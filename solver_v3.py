import rasterio
import geopandas as gpd

from bhume import load
from shapely.affinity import translate

from alignment import alignment_score

village = load("data/vadnerbhairav")

boundary = rasterio.open(
    "data/vadnerbhairav/boundaries.tif"
)

# Global drift discovered earlier
GLOBAL_DX = -4.398283970716875
GLOBAL_DY = 11.35060110874474

OFFSETS = [-6, -3, 0, 3, 6]

rows = []

for plot_number, row in village.plots.iterrows():

    geom = row.geometry

    # Step 1
    shifted = translate(
        geom,
        xoff=GLOBAL_DX / 111320,
        yoff=GLOBAL_DY / 111320
    )

    best_geom = shifted
    best_score = -1

    # Step 2
    for dx in OFFSETS:
        for dy in OFFSETS:

            candidate = translate(
                shifted,
                xoff=dx / 111320,
                yoff=dy / 111320
            )

            score = alignment_score(
                boundary,
                candidate
            )

            if score > best_score:
                best_score = score
                best_geom = candidate

    # Step 3
    recorded = row.recorded_area_sqm

    if recorded and recorded > 0:

        ratio = row.map_area_sqm / recorded

        area_conf = max(
            0,
            1 - abs(1 - ratio)
        )

    else:
        area_conf = 0.5

    boundary_conf = min(
        best_score * 1.5,
        1.0
    )

    confidence = (
        0.7 * boundary_conf
        +
        0.3 * area_conf
    )

    # Step 4
    if confidence < 0.40 or best_score < 0.12:

        status = "flagged"

        confidence = 0.0

    else:

        status = "corrected"

    rows.append({
        "plot_number": plot_number,
        "status": status,
        "confidence": confidence,
        "method_note":
            f"boundary_search score={best_score:.3f}",
        "geometry": best_geom
    })

preds = gpd.GeoDataFrame(
    rows,
    crs="EPSG:4326"
)

preds.to_file(
    "predictions_v3.geojson",
    driver="GeoJSON"
)

print("saved predictions_v3.geojson")
print(
    preds["status"].value_counts()
)