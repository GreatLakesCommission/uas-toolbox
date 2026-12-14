import arcpy

def getTextParameterMatch(paramNum, parameters = None, typeObject = ["MappingLayerObject"]):
    """Obtains "optional" Field Parameters.

    INPUTS:
    paramNum (int): parameter number
    parameters (list parameters) : list parameters (optional)

    RETURN (float/int, None): parameter value if set, None otherwise.
    """

    value = None
    if parameters is None:
        return None
    else:
        value = parameters[paramNum].value

    if value is None:
        return None
    try:

        if type(value) == list:
            nValues = []
            for i in value:
                v1 = None
                if hasattr(i[0], 'value'):
                    v1 = i[0].value
                val = [i[0] for el in  typeObject  if  el in str(type(i[0]))]
                if len(val):
                    v1 = i[0].name
                if type(i[0]) == str:
                    v1 = i[0]
                nValues.append([v1, i[1]])
            return nValues
    except:
        pass

    return parameters[paramNum].valueAsText
    
def rasterio_dataset_path(in_raster):
    """Resolve an ArcGIS raster input to a path Rasterio can open."""
    catalog_path = arcpy.Describe(in_raster).catalogPath
    lower_path = catalog_path.lower()
    marker = ".gdb"
    marker_index = lower_path.find(marker)
    if marker_index < 0:
        return catalog_path
    geodatabase_end = marker_index + len(marker)
    geodatabase_path = catalog_path[:geodatabase_end]
    dataset_name = catalog_path[geodatabase_end:].lstrip("\\/")
    dataset_name = dataset_name.replace("\\", "/")
    if not dataset_name:
        raise ValueError(
            "The input path identifies a geodatabase but not a raster dataset."
        )
    return f'OpenFileGDB:"{geodatabase_path}":{dataset_name}'