from bhume.geo import geom_to_imagery_crs
import rasterio
import numpy as np
from rasterio.features import rasterize


def alignment_score(boundary_src, geom):

    geom3857 = geom_to_imagery_crs(
        boundary_src,
        geom
    )

    minx, miny, maxx, maxy = geom3857.bounds

    row1, col1 = boundary_src.index(minx, maxy)
    row2, col2 = boundary_src.index(maxx, miny)

    rmin = max(0, min(row1, row2))
    rmax = min(boundary_src.height, max(row1, row2))

    cmin = max(0, min(col1, col2))
    cmax = min(boundary_src.width, max(col1, col2))

    if rmax <= rmin or cmax <= cmin:
        return 0.0

    patch = boundary_src.read(
        1,
        window=((rmin, rmax), (cmin, cmax))
    )

    transform = boundary_src.window_transform(
        rasterio.windows.Window(
            cmin,
            rmin,
            cmax - cmin,
            rmax - rmin
        )
    )

    edge_mask = rasterize(
        [(geom3857.boundary, 1)],
        out_shape=patch.shape,
        transform=transform
    )

    edge_pixels = np.sum(edge_mask)

    if edge_pixels == 0:
        return 0.0

    hits = np.sum(
        (edge_mask == 1) &
        (patch == 255)
    )

    return float(hits / edge_pixels)