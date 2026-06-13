from bhume import load, score
import geopandas as gpd

village = load("data/vadnerbhairav")

preds = gpd.read_file("predictions_v2.geojson")

print(score(preds, village))