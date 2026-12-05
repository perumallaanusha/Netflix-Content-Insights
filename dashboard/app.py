
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Netflix Content Insights",
    page_icon="🎬",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #111111;
    color: white;
}
[data-testid="stMetric"] {
    background-color: #242424;
    padding: 18px;
    border-radius: 10px;
}
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #D3D3D3 !important;
    opacity: 1 !important;
}
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #FFFFFF !important;
    opacity: 1 !important;
}
h1, h2, h3 {
    color: #E50914;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD DATASET ----------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_DIR / "data" / "netflix_cleaned.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    # Convert date_added into datetime
    data["date_added"] = pd.to_datetime(
        data["date_added"],
        errors="coerce"
    )

    # Extract year added from date_added
    data["year_added"] = data["date_added"].dt.year

    return data


try:
    df = load_data()
except FileNotFoundError:
    st.error("Dataset not found! Check your data folder.")
    st.stop()


# ---------------- HEADER ----------------

st.title("🎬 Netflix Content Insights")
st.markdown(
    "### Explore Netflix Movies and TV Shows"
)
st.markdown("---")


# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.title("Dashboard Filters")

# Content type filter
types = ["All"] + sorted(df["type"].dropna().unique().tolist())

selected_type = st.sidebar.selectbox(
    "Select Content Type",
    types
)

# Country filter
country_list = sorted(
    set(
        country.strip()
        for value in df["country"].dropna()
        for country in value.split(",")
        if country.strip()
    )
)

selected_countries = st.sidebar.multiselect(
    "Select Country",
    country_list
)

# Release year filter
min_year = int(df["release_year"].min())
max_year = int(df["release_year"].max())

selected_years = st.sidebar.slider(
    "Select Release Year Range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)


# ---------------- APPLY FILTERS ----------------

filtered_df = df.copy()

if selected_type != "All":
    filtered_df = filtered_df[
        filtered_df["type"] == selected_type
    ]

if selected_countries:
    filtered_df = filtered_df[
        filtered_df["country"].fillna("").apply(
            lambda value: any(
                country.strip() in selected_countries
                for country in value.split(",")
            )
        )
    ]

filtered_df = filtered_df[
    filtered_df["release_year"].between(
        selected_years[0],
        selected_years[1]
    )
]


# ---------------- KPI CARDS ----------------

st.subheader("Netflix Overview")

total_titles = len(filtered_df)

total_movies = (
    filtered_df["type"] == "Movie"
).sum()

total_shows = (
    filtered_df["type"] == "TV Show"
).sum()

total_countries = filtered_df["country"].dropna().apply(
    lambda value: len(value.split(","))
).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Titles", f"{total_titles:,}")
col2.metric("Movies", f"{total_movies:,}")
col3.metric("TV Shows", f"{total_shows:,}")
col4.metric("Country Entries", f"{total_countries:,}")

st.markdown("---")


# ---------------- CONTENT TYPE ANALYSIS ----------------

st.subheader("Movies vs TV Shows")

type_counts = (
    filtered_df["type"]
    .value_counts()
    .reset_index()
)

type_counts.columns = ["type", "count"]

fig_type = px.pie(
    type_counts,
    names="type",
    values="count",
    hole=0.45,
    title="Content Type Distribution",
    color_discrete_sequence=["#E50914", "#777777"]
)

st.plotly_chart(fig_type, use_container_width=True)


# ---------------- CONTENT ADDED BY YEAR ----------------

st.subheader("Content Added Over the Years")

year_data = (
    filtered_df.dropna(subset=["year_added"])
    .groupby(["year_added", "type"])
    .size()
    .reset_index(name="count")
)

if not year_data.empty:
    fig_year = px.bar(
        year_data,
        x="year_added",
        y="count",
        color="type",
        barmode="group",
        title="Netflix Titles Added Per Year",
        labels={
            "year_added": "Year Added",
            "count": "Number of Titles"
        },
        color_discrete_sequence=["#E50914", "#777777"]
    )

    st.plotly_chart(fig_year, use_container_width=True)
else:
    st.info("No year-added information available.")


# ---------------- TOP COUNTRIES ----------------

st.subheader("Top 10 Countries")

country_data = (
    filtered_df.dropna(subset=["country"])
    .assign(
        country=filtered_df["country"].str.split(",")
    )
    .explode("country")
)

country_data["country"] = country_data["country"].str.strip()

top_countries = (
    country_data["country"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_countries.columns = ["country", "count"]

if not top_countries.empty:
    fig_country = px.bar(
        top_countries,
        x="count",
        y="country",
        orientation="h",
        title="Top 10 Countries by Content",
        labels={
            "count": "Number of Titles",
            "country": "Country"
        },
        color="count",
        color_continuous_scale="reds"
    )

    fig_country.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig_country, use_container_width=True)


# ---------------- TOP GENRES ----------------

st.subheader("Popular Genres")

genre_data = (
    filtered_df.dropna(subset=["listed_in"])
    .assign(
        genre=filtered_df["listed_in"].str.split(",")
    )
    .explode("genre")
)

genre_data["genre"] = genre_data["genre"].str.strip()

top_genres = (
    genre_data["genre"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_genres.columns = ["genre", "count"]

if not top_genres.empty:
    fig_genre = px.bar(
        top_genres,
        x="count",
        y="genre",
        orientation="h",
        title="Top 10 Popular Genres",
        color="count",
        color_continuous_scale="reds"
    )

    fig_genre.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig_genre, use_container_width=True)


# ---------------- RATINGS ANALYSIS ----------------

st.subheader("Content Ratings Distribution")

rating_data = (
    filtered_df["rating"]
    .dropna()
    .value_counts()
    .reset_index()
)

rating_data.columns = ["rating", "count"]

if not rating_data.empty:
    fig_rating = px.bar(
        rating_data,
        x="rating",
        y="count",
        title="Netflix Content Ratings",
        color="count",
        color_continuous_scale="reds"
    )

    st.plotly_chart(fig_rating, use_container_width=True)


# ---------------- DATA TABLE ----------------

st.subheader("Netflix Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

st.caption("Netflix Content Insights | Data Analysis Project")
