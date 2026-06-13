import geopandas as gpd

from bhume import load, score

village = load("data/vadnerbhairav")

preds = gpd.read_file(
    "predictions_v3.geojson"
)

print(
    score(preds, village)
)