import numpy as np
from PIL import Image

def extract_ndvi():

    img=np.array(Image.open("tile.png"))

    return img.mean()/255