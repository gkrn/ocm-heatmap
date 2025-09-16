
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import io

st.set_page_config(page_title="Cognizant OCM 3.0 – Heatmap POC", layout="wide")

# ========== Styling ==========
st.markdown(
    """
    <style>
    h1 { color: #0033A1 !important; }
    section[data-testid="stSidebar"] {
        background-color: #F5F7FA;
    }
    .stDownloadButton > button {
        background-color: #0033A1 !important;
        color: white !important;
        border-radius: 6px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style="background-color:#0033A1; padding:12px; border-radius:8px; margin-bottom:20px;">
        <h1 style="color:white; margin:0;">Cognizant OCM 3.0 – POC</h1>
        <p style="color:#F0F0F0; margin:0;">Culture & Organization Design Heatmap</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ========== Sample Data ==========
sample = pd.DataFrame({
    "Department": ["Sales","Marketing","IT","HR","Finance","Ops"],
    "Resistance": [70,60,80,30,50,65],
    "Engagement": [50,55,40,70,60,45],
    "Readiness":  [40,45,35,60,55,50],
})

# ========== Upload or Edit ==========
st.write("Upload a CSV with columns: Department, Resistance, Engagement, Readiness")
upl = st.file_uploader("Upload CSV", type=["csv"])
if upl:
    df = pd.read_csv(upl)
else:
    st.info("No file uploaded. Using sample data below.")
    df = st.data_editor(sample, num_rows="dynamic")

# ========== Heatmap ==========
if "Department" in df.columns:
    metrics = [c for c in df.columns if c != "Department"]
    data = df[metrics].to_numpy(dtype=float)
    fig, ax = plt.subplots(figsize=(1.5+0.5*len(metrics), 1.2+0.5*len(df)))
    im = ax.imshow(data, cmap="Blues")

    ax.set_xticks(np.arange(len(metrics)))
    ax.set_yticks(np.arange(len(df)))
    ax.set_xticklabels(metrics, rotation=45, ha="right")
    ax.set_yticklabels(df["Department"].tolist())

    for i in range(len(df)):
        for j in range(len(metrics)):
            ax.text(j, i, int(data[i, j]), ha="center", va="center", color="black")

    fig.colorbar(im, ax=ax)
    st.pyplot(fig, clear_figure=True)

    # Download
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", dpi=200)
    st.download_button("⬇️ Download Heatmap PNG", data=buf.getvalue(), file_name="heatmap.png", mime="image/png")
else:
    st.error("CSV must include a 'Department' column.")
