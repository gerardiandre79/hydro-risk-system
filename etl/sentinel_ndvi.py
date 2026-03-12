import rasterio
import numpy as np

def compute_ndvi(red_band, nir_band):

    red=rasterio.open(red_band).read(1).astype(float)
    nir=rasterio.open(nir_band).read(1).astype(float)

    ndvi=(nir-red)/(nir+red)

    return np.nanmean(ndvi)