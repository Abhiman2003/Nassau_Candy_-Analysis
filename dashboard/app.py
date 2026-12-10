
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Nassau Candy | Supply Chain Analytics",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# PROFESSIONAL DARK NAVY DASHBOARD DESIGN
# ==========================================

st.markdown("""
<style>

/* Main dashboard background */
.stApp {
    background-color: #101827;
    color: #F1F5F9;
}

/* Main content area */
[data-testid="stMain"] {
    background-color: #101827;
}

/* Main headings */
h1, h2, h3, h4 {
    color: #FFFFFF !important;
}

/* Normal text */
.stApp p,
.stApp label,
.stApp span {
    color: #D6E0EE;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #172438;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #1C2B40;
    border: 1px solid #30445F;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.20);
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #AFC4DC !important;
    font-weight: 600;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: 700;
}

/* KPI delta */
[data-testid="stMetricDelta"] {
    color: #65D6A3 !important;
}

/* Select boxes and multiselects */
[data-baseweb="select"] > div {
    background-color: #243750;
    border-color: #405875;
    color: #FFFFFF;
}

/* Input fields */
.stTextInput input,
.stNumberInput input {
    background-color: #243750;
    color: #FFFFFF;
    border-color: #405875;
}

/* Tables */
[data-testid="stDataFrame"] {
    background-color: #1C2B40;
    border: 1px solid #30445F;
    border-radius: 12px;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #1C2B40;
    border: 1px solid #30445F;
    border-radius: 10px;
}

/* Download button */
div[data-testid="stDownloadButton"] button {
    background-color: #2878B5;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 10px 18px;
    font-weight: 600;
}

div[data-testid="stDownloadButton"] button:hover {
    background-color: #3698D8;
    color: #FFFFFF;
}

/* Horizontal divider */
hr {
    border-color: #30445F !important;
}

/* Captions */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #AFC4DC !important;
}

/* Sidebar metric */
[data-testid="stSidebar"] [data-testid="stMetric"] {
    background-color: #243750;
    border-color: #405875;
}

/* Alerts and notifications */
.stAlert {
    background-color: #243750;
    border: 1px solid #405875;
    color: #FFFFFF;
}

/* Footer */
.dashboard-subtitle {
    color: #AFC4DC;
    font-size: 16px;
    margin-top: -10px;
}

/* General spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv("notebooks/feature_engineered_data.csv")

try:
    df = load_data()
except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()

required_columns = [
    "Order ID",
    "Region",
    "Ship Mode",
    "Product Name",
    "State/Province",
    "Sales",
    "Gross Profit",
    "Cost",
    "Units"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing required columns: {missing_columns}")
    st.stop()

# ==========================================
# 4. FACTORY MAPPING
# ==========================================

factory_mapping = {
    "Wonka Bar - Nutty Crunch Surprise": "Lot's O' Nuts",
    "Wonka Bar - Fudge Mallows": "Lot's O' Nuts",
    "Wonka Bar -Scrumdiddlyumptious": "Lot's O' Nuts",
    "Wonka Bar - Milk Chocolate": "Wicked Choccy's",
    "Wonka Bar - Triple Dazzle Caramel": "Wicked Choccy's",
    "Laffy Taffy": "Sugar Shack",
    "SweeTARTS": "Sugar Shack",
    "Nerds": "Sugar Shack",
    "Fun Dip": "Sugar Shack",
    "Fizzy Lifting Drinks": "Sugar Shack",
    "Everlasting Gobstopper": "Secret Factory",
    "Hair Toffee": "The Other Factory",
    "Lickable Wallpaper": "Secret Factory",
    "Wonka Gum": "Secret Factory",
    "Kazookles": "The Other Factory"
}

if "Factory" not in df.columns:
    df["Factory"] = df["Product Name"].map(factory_mapping)
else:
    df["Factory"] = df["Factory"].fillna(
        df["Product Name"].map(factory_mapping)
    )

if df["Factory"].isna().any():
    st.warning("Some products have not been assigned to a factory.")

# ==========================================
# 5. DASHBOARD HEADER
# ==========================================

st.title("🍬 Nassau Candy")
st.markdown(
    '<p class="dashboard-subtitle">'
    'Supply Chain Analytics | Business Performance Dashboard'
    '</p>',
    unsafe_allow_html=True
)

st.caption(
    "Explore sales, profitability, factory performance, "
    "geographic distribution and shipping operations."
)

# ==========================================
# 6. GLOBAL FILTERS
# ==========================================

st.sidebar.title("🔎 Dashboard Filters")
st.sidebar.caption("Customize your analysis")

regions = sorted(df["Region"].dropna().unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    options=regions,
    default=regions
)

factories = sorted(df["Factory"].dropna().unique())

selected_factories = st.sidebar.multiselect(
    "Select Factory",
    options=factories,
    default=factories
)

ship_modes = sorted(df["Ship Mode"].dropna().unique())

selected_ship_modes = st.sidebar.multiselect(
    "Select Shipping Mode",
    options=ship_modes,
    default=ship_modes
)

# Apply filters
filtered_df = df[
    df["Region"].isin(selected_regions)
    & df["Factory"].isin(selected_factories)
    & df["Ship Mode"].isin(selected_ship_modes)
].copy()

st.sidebar.divider()
st.sidebar.metric("Filtered Records", f"{len(filtered_df):,}")

st.sidebar.caption(
    f"Available records: {len(df):,}"
)

if filtered_df.empty:
    st.warning(
        "No records match your selected filters. "
        "Please change your filter selections."
    )
    st.stop()

# Use filtered data throughout dashboard
df = filtered_df

# ==========================================
# 7. KPI CALCULATIONS
# ==========================================

total_orders = df["Order ID"].nunique()
total_sales = df["Sales"].sum()
total_profit = df["Gross Profit"].sum()
total_cost = df["Cost"].sum()
total_units = df["Units"].sum()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales else 0
)

# ==========================================
# 8. KPI CARDS
# ==========================================

st.divider()
st.header("📌 Business Performance Overview")

k1, k2, k3 = st.columns(3)

k1.metric(
    "Total Orders",
    f"{total_orders:,}"
)

k2.metric(
    "Total Sales",
    f"${total_sales:,.2f}"
)

k3.metric(
    "Total Gross Profit",
    f"${total_profit:,.2f}"
)

k4, k5, k6 = st.columns(3)

k4.metric(
    "Gross Profit Margin",
    f"{profit_margin:.2f}%"
)

k5.metric(
    "Total Cost",
    f"${total_cost:,.2f}"
)

k6.metric(
    "Total Units Sold",
    f"{total_units:,}"
)

# ==========================================
# 9. PLOTLY THEME
# ==========================================

plot_colors = [
    "#17365D",
    "#2878B5",
    "#55A6D9",
    "#78C3C8",
    "#A6C8E0",
    "#52677F"
]

# ==========================================
# 10. REGIONAL SALES AND PROFIT
# ==========================================

st.divider()
st.header("📊 Regional Sales & Profit Analysis")

region_analysis = (
    df.groupby("Region")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

r1, r2 = st.columns(2)

with r1:
    fig = px.bar(
        region_analysis.sort_values("Total_Sales"),
        x="Region",
        y="Total_Sales",
        color="Region",
        color_discrete_sequence=plot_colors,
        text_auto=".2s",
        title="Total Sales by Region"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False,
        yaxis_title="Sales ($)",
        xaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

with r2:
    fig = px.bar(
        region_analysis.sort_values("Total_Gross_Profit"),
        x="Region",
        y="Total_Gross_Profit",
        color="Region",
        color_discrete_sequence=plot_colors,
        text_auto=".2s",
        title="Gross Profit by Region"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False,
        yaxis_title="Gross Profit ($)",
        xaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 11. FACTORY PERFORMANCE
# ==========================================

st.divider()
st.header("🏭 Factory Performance Analysis")

factory_analysis = (
    df.groupby("Factory")
    .agg(
        Total_Orders=("Order ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum"),
        Total_Cost=("Cost", "sum"),
        Total_Units=("Units", "sum")
    )
    .reset_index()
)

factory_analysis["Profit_Margin_%"] = (
    factory_analysis["Total_Gross_Profit"]
    / factory_analysis["Total_Sales"] * 100
)

st.subheader("Factory Performance Summary")

st.dataframe(
    factory_analysis.sort_values(
        "Total_Sales", ascending=False
    ).style.format({
        "Total_Sales": "${:,.2f}",
        "Total_Gross_Profit": "${:,.2f}",
        "Total_Cost": "${:,.2f}",
        "Profit_Margin_%": "{:.2f}%"
    }),
    use_container_width=True,
    hide_index=True
)

f1, f2 = st.columns(2)

with f1:
    fig = px.bar(
        factory_analysis.sort_values("Total_Sales"),
        x="Total_Sales",
        y="Factory",
        orientation="h",
        color="Factory",
        color_discrete_sequence=plot_colors,
        text_auto=".2s",
        title="Sales by Factory"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False,
        xaxis_title="Sales ($)",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

with f2:
    fig = px.bar(
        factory_analysis.sort_values("Total_Gross_Profit"),
        x="Total_Gross_Profit",
        y="Factory",
        orientation="h",
        color="Factory",
        color_discrete_sequence=plot_colors,
        text_auto=".2s",
        title="Gross Profit by Factory"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False,
        xaxis_title="Gross Profit ($)",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 12. PRODUCT PERFORMANCE
# ==========================================

st.divider()
st.header("🍫 Product Performance Analysis")

product_analysis = (
    df.groupby("Product Name")
    .agg(
        Total_Orders=("Order ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum"),
        Total_Units=("Units", "sum")
    )
    .reset_index()
)

product_analysis["Profit_Margin_%"] = (
    product_analysis["Total_Gross_Profit"]
    / product_analysis["Total_Sales"] * 100
)

st.subheader("Product Performance Summary")

st.dataframe(
    product_analysis.sort_values(
        "Total_Sales", ascending=False
    ).style.format({
        "Total_Sales": "${:,.2f}",
        "Total_Gross_Profit": "${:,.2f}",
        "Profit_Margin_%": "{:.2f}%"
    }),
    use_container_width=True,
    hide_index=True
)

p1, p2 = st.columns(2)

with p1:
    top_sales = product_analysis.nlargest(10, "Total_Sales")

    fig = px.bar(
        top_sales.sort_values("Total_Sales"),
        x="Total_Sales",
        y="Product Name",
        orientation="h",
        color="Total_Sales",
        color_continuous_scale="Blues",
        text_auto=".2s",
        title="Top 10 Products by Sales"
    )

    fig.update_layout(
        template="plotly_white",
        coloraxis_showscale=False,
        xaxis_title="Sales ($)",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

with p2:
    top_profit = product_analysis.nlargest(
        10, "Total_Gross_Profit"
    )

    fig = px.bar(
        top_profit.sort_values("Total_Gross_Profit"),
        x="Total_Gross_Profit",
        y="Product Name",
        orientation="h",
        color="Total_Gross_Profit",
        color_continuous_scale="Teal",
        text_auto=".2s",
        title="Top 10 Products by Gross Profit"
    )

    fig.update_layout(
        template="plotly_white",
        coloraxis_showscale=False,
        xaxis_title="Gross Profit ($)",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 13. GEOGRAPHIC ANALYSIS
# ==========================================

st.divider()
st.header("🌎 Geographic Performance Analysis")

states = sorted(df["State/Province"].dropna().unique())

selected_states = st.multiselect(
    "Filter by State / Province",
    options=states,
    default=states
)

geo_df = df[
    df["State/Province"].isin(selected_states)
]

state_analysis = (
    geo_df.groupby("State/Province")
    .agg(
        Total_Orders=("Order ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

g1, g2 = st.columns(2)

with g1:
    top_states = state_analysis.nlargest(10, "Total_Sales")

    fig = px.bar(
        top_states.sort_values("Total_Sales"),
        x="Total_Sales",
        y="State/Province",
        orientation="h",
        color="Total_Sales",
        color_continuous_scale="Blues",
        text_auto=".2s",
        title="Top 10 States by Sales"
    )

    fig.update_layout(
        template="plotly_white",
        coloraxis_showscale=False,
        xaxis_title="Sales ($)",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

with g2:
    top_states_profit = state_analysis.nlargest(
        10, "Total_Gross_Profit"
    )

    fig = px.bar(
        top_states_profit.sort_values("Total_Gross_Profit"),
        x="Total_Gross_Profit",
        y="State/Province",
        orientation="h",
        color="Total_Gross_Profit",
        color_continuous_scale="Teal",
        text_auto=".2s",
        title="Top 10 States by Gross Profit"
    )

    fig.update_layout(
        template="plotly_white",
        coloraxis_showscale=False,
        xaxis_title="Gross Profit ($)",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

st.subheader("State-Level Performance Table")

st.dataframe(
    state_analysis.sort_values(
        "Total_Sales", ascending=False
    ).style.format({
        "Total_Sales": "${:,.2f}",
        "Total_Gross_Profit": "${:,.2f}"
    }),
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 14. FACTORY-TO-CUSTOMER ROUTE ANALYSIS
# ==========================================

st.divider()
st.header("🚚 Factory-to-Customer Route Analysis")

region_routes = (
    df.assign(
        **{
            "Factory → Region":
            df["Factory"].astype(str) + " → " + df["Region"].astype(str)
        }
    )
    .groupby("Factory → Region")
    .agg(
        Total_Orders=("Order ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

state_routes = (
    df.assign(
        **{
            "Factory → State":
            df["Factory"].astype(str) + " → " +
            df["State/Province"].fillna("Unknown").astype(str)
        }
    )
    .groupby("Factory → State")
    .agg(
        Total_Orders=("Order ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

route1, route2 = st.columns(2)

with route1:
    top_routes_sales = region_routes.nlargest(
        10, "Total_Sales"
    ).sort_values("Total_Sales")

    fig = px.bar(
        top_routes_sales,
        x="Total_Sales",
        y="Factory → Region",
        orientation="h",
        color="Total_Sales",
        color_continuous_scale="Blues",
        text_auto=".2s",
        title="Top 10 Routes by Sales"
    )

    fig.update_layout(
        template="plotly_white",
        coloraxis_showscale=False,
        xaxis_title="Sales ($)",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

with route2:
    top_routes_profit = region_routes.nlargest(
        10, "Total_Gross_Profit"
    ).sort_values("Total_Gross_Profit")

    fig = px.bar(
        top_routes_profit,
        x="Total_Gross_Profit",
        y="Factory → Region",
        orientation="h",
        color="Total_Gross_Profit",
        color_continuous_scale="Teal",
        text_auto=".2s",
        title="Top 10 Routes by Gross Profit"
    )

    fig.update_layout(
        template="plotly_white",
        coloraxis_showscale=False,
        xaxis_title="Gross Profit ($)",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

st.subheader("Factory-to-State Route Details")

st.dataframe(
    state_routes.sort_values(
        "Total_Sales", ascending=False
    ).head(20).style.format({
        "Total_Sales": "${:,.2f}",
        "Total_Gross_Profit": "${:,.2f}"
    }),
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 15. SHIPPING MODE ANALYSIS
# ==========================================

st.divider()
st.header("📦 Shipping Mode Analysis")

ship_analysis = (
    df.groupby("Ship Mode")
    .agg(
        Total_Orders=("Order ID", "nunique"),
        Total_Sales=("Sales", "sum"),
        Total_Gross_Profit=("Gross Profit", "sum"),
        Total_Units=("Units", "sum")
    )
    .reset_index()
)

ship_analysis["Profit_Margin_%"] = (
    ship_analysis["Total_Gross_Profit"]
    / ship_analysis["Total_Sales"] * 100
)

st.subheader("Shipping Mode Summary")

st.dataframe(
    ship_analysis.sort_values(
        "Total_Orders", ascending=False
    ).style.format({
        "Total_Sales": "${:,.2f}",
        "Total_Gross_Profit": "${:,.2f}",
        "Profit_Margin_%": "{:.2f}%"
    }),
    use_container_width=True,
    hide_index=True
)

s1, s2 = st.columns(2)

with s1:
    fig = px.bar(
        ship_analysis.sort_values("Total_Orders"),
        x="Total_Orders",
        y="Ship Mode",
        orientation="h",
        color="Ship Mode",
        color_discrete_sequence=plot_colors,
        text_auto=".2s",
        title="Orders by Shipping Mode"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False,
        xaxis_title="Number of Orders",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

with s2:
    fig = px.bar(
        ship_analysis.sort_values("Total_Gross_Profit"),
        x="Total_Gross_Profit",
        y="Ship Mode",
        orientation="h",
        color="Ship Mode",
        color_discrete_sequence=plot_colors,
        text_auto=".2s",
        title="Gross Profit by Shipping Mode"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False,
        xaxis_title="Gross Profit ($)",
        yaxis_title=""
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 16. DATA QUALITY NOTE
# ==========================================

st.divider()
st.header("🔍 Data Quality & Limitations")

with st.expander("Important note about delivery dates"):
    st.warning(
        "The source dataset contains implausible intervals between "
        "Order Date and Ship Date. Previous validation found lead "
        "times ranging from 904 to 1,642 days. These values require "
        "source verification."
    )

    st.write(
        "For this reason, delivery lead-time performance is not "
        "presented as a reliable operational KPI in this dashboard."
    )

# ==========================================
# 17. FILTERED DATA DOWNLOAD
# ==========================================

st.divider()
st.header("📁 Download Filtered Dataset")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data (CSV)",
    data=csv_data,
    file_name="nassau_candy_filtered_data.csv",
    mime="text/csv"
)

# ==========================================
# 18. DATASET PREVIEW & FOOTER
# ==========================================

with st.expander("Preview Filtered Dataset"):
    st.dataframe(
        df.head(20),
        use_container_width=True,
        hide_index=True
    )

st.caption(
    f"Showing {len(df):,} filtered records | "
    f"{len(df.columns)} columns | "
    "Nassau Candy Supply Chain Analytics"
)

st.markdown(
    """
    <div style="text-align:center; color:#718096; padding:20px;">
        Nassau Candy Supply Chain Analytics |
        Built with Python, Pandas, Streamlit and Plotly
    </div>
    """,
    unsafe_allow_html=True
)
