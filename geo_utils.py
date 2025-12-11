from shapely.geometry import Point, Polygon

# -----------------------------------------------------------
# Ambil geojson dari berbagai versi streamlit-folium
# -----------------------------------------------------------
def extract_geojson(map_state: dict):
    if not isinstance(map_state, dict):
        return None

    keys = [
        "last_drawn", "last_drawn_feature", "last_active_drawing",
        "all_drawings", "drawn_features", "last_object", "last_feature",
        "features", "geojson", "drawnFeatureCollection", "all_drawn_features"
    ]

    for key in keys:
        if key in map_state:
            val = map_state[key]

            if isinstance(val, dict) and "type" in val:
                return val

            if isinstance(val, list):
                return {"type": "FeatureCollection", "features": val}

    # Deep search
    def search(obj):
        if isinstance(obj, dict):
            if obj.get("type") in ("Feature", "FeatureCollection"):
                return obj
            for v in obj.values():
                found = search(v)
                if found:
                    return found

        elif isinstance(obj, list):
            for item in obj:
                found = search(item)
                if found:
                    return found

        return None

    return search(map_state)


# -----------------------------------------------------------
# Seleksi titik dalam polygon
# -----------------------------------------------------------
def select_points(df, polygon_coords):
    polygon = Polygon(polygon_coords)
    selected = []

    for _, row in df.iterrows():
        point = Point(row["longitude"], row["latitude"])
        if polygon.contains(point) or polygon.touches(point):
            selected.append(row)

    import pandas as pd
    return pd.DataFrame(selected)
