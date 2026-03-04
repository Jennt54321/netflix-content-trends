# Netflix Movie Recommender

A simple analysis of Netflix titles and a basic content-based movie recommendation system using TF-IDF and cosine similarity.

## Features

- **Data cleaning and preprocessing**: Null handling, duplicate removal, datetime conversion, and normalization of cast, director, and genre fields.
- **Exploratory data analysis (EDA)**: TV Show vs Movie distribution (pie chart), TV season-count distribution (histogram), and proportion of single-season shows.
- **Content-based movie recommender**: Uses RAKE-extracted keywords from descriptions and TF-IDF on combined text (title, director, cast, country, rating, genres), then cosine similarity for recommendations.

## Project structure

```
netflix-movie-recommender/
├── dataset/
│   └── netflix_titles.csv
├── notebooks/
│   ├── EDA.py
│   └── recommendation.py
├── src/
│   └── data_cleaning.py
├── requirements.txt
└── README.md
```

Run all commands from the **repository root** so `dataset/` and `src` imports resolve correctly.

## Dataset

The data is from Kaggle: [Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivam2503/dataset). The file `dataset/netflix_titles.csv` is included in this repo.

## Setup

1. Clone the repo and go to its root:
   ```bash
   cd netflix-movie-recommender
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Download NLTK data required by the recommendation script:
   ```bash
   python -c "import nltk; nltk.download('punkt')"
   ```

## Usage

**Run EDA** (plots and summary stats):

```bash
python notebooks/EDA.py
```

**Run the movie recommender** (prompts for a movie title and number of recommendations):

```bash
python notebooks/recommendation.py
```

Example: enter a movie name (e.g. `Inception`) and a number (e.g. `5`) to get the top 5 similar movies.

## Credits / references

This project builds on ideas and code from the following Kaggle notebooks:

- [Netflix Recommendation Engine](https://www.kaggle.com/code/eward96/netflix-recommendation-engine/notebook) (cast, director, country, rating, genres)
- [Netflix Movies and Shows — Plotly Recommender](https://www.kaggle.com/code/vikassingh1996/netflix-movies-and-shows-plotly-recommender-sys) (data cleaning)
- [Netflix Data Visualization](https://www.kaggle.com/code/joshuaswords/netflix-data-visualization/notebook)

The recommendation pipeline here extends those approaches with **TF-IDF** and **RAKE** keyword extraction from descriptions, and focuses on **movies** only (movies make up the majority of the dataset; TV data is used in EDA but not in the recommender).
