import streamlit as st
import pandas as pd
from streamlit_folium import st_folium

from map_utils import create_map
from geo_utils import extract_geojson, select_points
from export_utils import export_excel

st.set_page_config(layout="wide")

st.title("Excel → Map → Draw Polygon → Select → Export")

uploaded = st.file_uploader("Upload Excel (wajib latitude & longitude)", type=["xlsx"])

if uploaded:
    df = pd.read_excel(uploaded)
    df.columns = [c.lower().strip() for c in df.columns]

    if "latitude" not in df.columns or "longitude" not in df.columns:
        st.error("Excel wajib ada kolom 'latitude' dan 'longitude'.")
        st.stop()

    st.subheader("Preview Data")
    st.dataframe(df)

    # ----------------------------
    # TAMPILKAN MAP
    # ----------------------------
    st.subheader("Peta Interaktif")

    m = create_map(df)

    map_state = st_folium(
        m,
        height=600,   # ← WAJIB ANGKA, JANGAN STRING
        width="100%",
        returned_objects=[
            "last_drawn",
            "all_drawings",
            "last_object",
        ]
    )

    # ----------------------------
    # EXTRACT GEOJSON
    # ----------------------------
    geojson = extract_geojson(map_state)

    if geojson:
        st.success("Shape terdeteksi!")
        st.json(geojson)

        features = geojson.get("features", [])
        if features:
            coords = features[0]["geometry"]["coordinates"][0]

            result = select_points(df, coords)

            st.subheader("Hasil Seleksi")
            st.dataframe(result)

            if not result.empty:
                st.download_button(
                    "Download Excel",
                    data=export_excel(result),
                    file_name="hasil_seleksi.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
    else:
        st.info("Gambar rectangle/polygon terlebih dahulu.")
