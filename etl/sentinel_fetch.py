import requests

def download_tile():

    url="https://services.sentinel-hub.com/ogc/wms"

    params={
        "SERVICE":"WMS",
        "REQUEST":"GetMap",
        "LAYERS":"NDVI",
        "WIDTH":512,
        "HEIGHT":512
    }

    r=requests.get(url,params=params)

    open("tile.png","wb").write(r.content)

if __name__=="__main__":

    download_tile()