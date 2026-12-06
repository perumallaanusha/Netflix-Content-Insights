# 🎬 Netflix Content Insights

An interactive data analytics dashboard built using **Python, Pandas, Plotly, and Streamlit** to explore Netflix movies and TV shows. This project provides insights into Netflix's content library through data analysis, interactive visualizations, and dynamic filters.

## 🚀 Live Dashboard

**[View Netflix Content Insights](https://my-netflix-data-project.streamlit.app/)**

## 📸 Dashboard Preview

![Netflix Content Insights Dashboard](images/netflix_dashboard.png)

## 📌 Project Overview

Netflix Content Insights is a data analytics project designed to explore and understand the distribution of movies and TV shows available on Netflix.

The dashboard allows users to interactively analyze Netflix content based on content type, country, and release year range.

## ✨ Key Features

- **Interactive Dashboard:** Explore Netflix content through an interactive Streamlit application.
- **KPI Cards:** Display total titles, movies, TV shows, and country entries.
- **Content Type Analysis:** Compare the distribution of movies and TV shows.
- **Country Analysis:** Explore Netflix content across different countries.
- **Release Year Analysis:** Analyze content trends across different years.
- **Genre Analysis:** Identify the most popular genres on Netflix.
- **Content Ratings Analysis:** Explore the distribution of content ratings.
- **Dynamic Filters:** Filter dashboard results by content type, country, and release year range.
- **Interactive Visualizations:** Explore insights through interactive Plotly charts.
- **Dataset Preview:** View Netflix dataset records directly in the dashboard.

## 📊 Dashboard Sections

The dashboard includes the following analytical sections:

1. Netflix Overview
2. Movies vs TV Shows
3. Content Added Over the Years
4. Top 10 Countries
5. Popular Genres
6. Content Ratings Distribution
7. Netflix Dataset Preview

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Plotly | Interactive visualizations |
| Streamlit | Dashboard development |
| Jupyter Notebook | Exploratory Data Analysis |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
Netflix-Content-Insights/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── netflix_cleaned.csv
│   └── netflix_titles.csv
│
├── images/
│   └── netflix_dashboard.png
│
├── notebooks/
│   └── Netflix_Content_Insights.ipynb
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 📊 Dataset

**Dataset:** Netflix Movies and TV Shows

**Source:** [Kaggle – Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows)

The dataset contains information about Netflix movies and TV shows, including:

- Title
- Director
- Cast
- Country
- Date Added
- Release Year
- Rating
- Duration
- Listed In
- Description

**Dataset License:** CC0: Public Domain (as indicated on the Kaggle dataset page).

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

**1. Clone the repository**

```bash
git clone https://github.com/perumallaanusha/Netflix-Content-Insights.git
```

**2. Navigate to the project directory**

```bash
cd Netflix-Content-Insights
```

**3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
streamlit run dashboard/app.py
```

**5. Open the dashboard**

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

## 🧪 Testing and Validation

- Successfully deployed the dashboard using Streamlit Community Cloud.
- Verified that all three dashboard filters work correctly on the deployed application.
- Tested content type filtering.
- Tested country filtering.
- Tested release year range filtering.
- Confirmed that dashboard visualizations and KPI cards update based on the selected filters.

## 🌐 Deployment

The application is deployed using **Streamlit Community Cloud**.

**Live Dashboard:** https://my-netflix-data-project.streamlit.app/

## 👩‍💻 Author

**Perumalla Anusha**

GitHub: [perumallaanusha](https://github.com/perumallaanusha)

---

⭐ If you find this project interesting, feel free to explore the repository and the live dashboard!
