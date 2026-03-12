import cdsapi

def fetch_soil_moisture():

    c = cdsapi.Client()

    c.retrieve(
        'reanalysis-era5-land',
        {
            'variable': 'volumetric_soil_water_layer_1',
            'year': '2025',
            'month': '03',
            'day': '01',
            'time': '12:00',
            'format': 'netcdf'
        },
        'soil.nc')