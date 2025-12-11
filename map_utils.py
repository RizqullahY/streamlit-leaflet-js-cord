import folium
from folium import plugins

def create_map(df):
    center = [df["latitude"].mean(), df["longitude"].mean()]

    # Map
    m = folium.Map(
        location=center,
        zoom_start=4,              # lebih jauh biar titik terlihat
        tiles="OpenStreetMap"
    )

    # Fullscreen
    plugins.Fullscreen().add_to(m)

    # Marker cluster dengan setting lebih longgar
    cluster = plugins.MarkerCluster(
        options={
            "disableClusteringAtZoom": 5,   # titik sudah kelihatan dari jauh
            "spiderfyOnMaxZoom": True
        }
    ).add_to(m)

    # Tambahkan titik
    for _, row in df.iterrows():
        folium.Marker(
            location=[row["latitude"], row["longitude"]],
            popup=f"{row['latitude']}, {row['longitude']}"
        ).add_to(cluster)

    # Drawing tool
    draw = plugins.Draw(
        draw_options={
            "polyline": False,
            "circle": False,
            "circlemarker": False,
            "marker": False,
            "rectangle": True,
            "polygon": True
        }
    )
    draw.add_to(m)

    return m
