"""Set GDAL_DATA otomatis sebelum geopandas/pyogrio/rasterio dipakai."""
import os, sys
from pathlib import Path

def set_gdal_data():
    if os.environ.get("GDAL_DATA") and (Path(os.environ["GDAL_DATA"]) / "header.dxf").exists():
        return os.environ["GDAL_DATA"]
    env = Path(sys.prefix)
    kandidat = [
        env / "Library" / "share" / "gdal",
        env / "Lib" / "site-packages" / "pyogrio" / "gdal_data",
        env / "Lib" / "site-packages" / "rasterio" / "gdal_data",
    ]
    for p in kandidat:
        if (p / "header.dxf").exists():
            os.environ["GDAL_DATA"] = str(p)
            return str(p)
    for p in env.rglob("header.dxf"):          # cadangan: cari di seluruh env
        os.environ["GDAL_DATA"] = str(p.parent)
        return str(p.parent)
    return None

GDAL_DATA = set_gdal_data()
