import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Prototype Dashboard", layout="wide")


# -----------------------------
# Cache Excel Reading
# -----------------------------
@st.cache_data
def load_excel(uploaded_file, sheet_name):
    return pd.read_excel(uploaded_file, sheet_name=sheet_name)


# -----------------------------
# Page Title
# -----------------------------
st.title("📊 Radiative Cooling Dashboard")

uploaded_file = st.file_uploader(
    "Upload Excel File",
    type=["xlsx"]
)

if uploaded_file is not None:

    excel_file = pd.ExcelFile(uploaded_file)

    sheet_name = st.selectbox(
        "Select Sheet",
        excel_file.sheet_names
    )

    df = load_excel(uploaded_file, sheet_name)

    # -----------------------------
    # Required Columns Check
    # -----------------------------
    required_columns = [
        "Scan Relative Time",
        "Surface Temp",
        "Ambient T0 (°C)",
        "Indoor Air Temp",
        "TES- inlet",
        "TES- outlet",
        "Panel- Inlet",
        "Panel- outlet"
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        st.error(f"❌ Missing Columns:\n\n{missing}")
        st.stop()

    st.success("✅ Excel File Uploaded Successfully")

    # -----------------------------
    # Time Formatting
    # -----------------------------
    df["Scan Relative Time"] = (
        df["Scan Relative Time"]
        .astype(str)
    )

    time = df.index

    tick_step = max(1, len(df) // 8)

    tick_labels = df["Scan Relative Time"].str[:5]

    # -----------------------------
    # Data Preview
    # -----------------------------
    st.subheader("Uploaded Data")

    st.dataframe(
        df,
        use_container_width=True
    )

    # -----------------------------
    # Statistics
    # -----------------------------
    st.subheader("Dashboard Statistics")

    c1, c2 = st.columns(2)

    c1.metric(
        "Total Rows",
        len(df)
    )

    c2.metric(
        "Total Columns",
        len(df.columns)
    )

    with st.expander("📈 Summary Statistics"):
        st.write(df.describe())

    # -----------------------------
    # Two Line Graph
    # -----------------------------
    def line_graph(title, y1, y2, label1, label2):

        fig = go.Figure()

        fig.add_trace(
            go.Scattergl(
                x=time,
                y=df[y1],
                mode="lines",
                name=label1,
                line=dict(width=3)
            )
        )

        fig.add_trace(
            go.Scattergl(
                x=time,
                y=df[y2],
                mode="lines",
                name=label2,
                line=dict(width=3)
            )
        )

        fig.update_layout(
            title=title,
            template="plotly_white",
            height=400,
            hovermode="x unified",
            xaxis_title="Time (HH:MM)",
            yaxis_title="Temperature (°C)",
            legend=dict(
                orientation="h",
                y=1.1,
                x=0
            ),
            xaxis=dict(
                tickmode="array",
                tickvals=time[::tick_step],
                ticktext=tick_labels.iloc[::tick_step]
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # -----------------------------
    # Single Line Graph
    # -----------------------------
    def single_graph(title, y):

        fig = go.Figure()

        fig.add_trace(
            go.Scattergl(
                x=time,
                y=df[y],
                mode="lines",
                name=y,
                line=dict(width=3)
            )
        )

        fig.update_layout(
            title=title,
            template="plotly_white",
            height=400,
            hovermode="x unified",
            xaxis_title="Time (HH:MM)",
            yaxis_title="Temperature (°C)",
            xaxis=dict(
                tickmode="array",
                tickvals=time[::tick_step],
                ticktext=tick_labels.iloc[::tick_step]
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # -----------------------------
    # Dashboard Graphs
    # -----------------------------
    st.subheader("📈 Dashboard Graphs")

    # Row 1
    col1, col2, col3 = st.columns(3)

    with col1:
        line_graph(
            "Surface Temp vs Ambient Temp",
            "Surface Temp",
            "Ambient T0 (°C)",
            "Surface Temp",
            "Ambient Temp"
        )

    with col2:
        line_graph(
            "Indoor Air Temp vs Ambient Temp",
            "Indoor Air Temp",
            "Ambient T0 (°C)",
            "Indoor Air Temp",
            "Ambient Temp"
        )

    with col3:
        line_graph(
            "TES Inlet vs TES Outlet",
            "TES- inlet",
            "TES- outlet",
            "TES Inlet",
            "TES Outlet"
        )

    # Row 2
    col4, col5 = st.columns(2)

    with col4:
        single_graph(
            "Indoor Air Temp vs Time",
            "Indoor Air Temp"
        )

    with col5:
        line_graph(
            "Panel Inlet vs Panel Outlet",
            "Panel- Inlet",
            "Panel- outlet",
            "Panel Inlet",
            "Panel Outlet"
        )

else:
    st.info("📂 Please upload an Excel (.xlsx) file.")py