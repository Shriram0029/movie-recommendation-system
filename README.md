<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/banners/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/banners/hero-light.svg" />
    <img alt="Movie Recommendation System — Cinematic Intelligence" src="./assets/readme/banners/hero-dark.svg" width="100%" />
  </picture>
</div>

# 🎬 Content-Based Movie Recommendation System

> A content-based machine learning recommendation engine built with **Python**, **Scikit-learn (TF-IDF + Cosine Similarity)**, **difflib**, and **Streamlit**, operating over **4,803** films.

---

## 📑 Table of Contents

- [01 — Project Overview](#01--project-overview)
- [02 — Problem Statement and Objectives](#02--problem-statement-and-objectives)
- [03 — Core Features](#03--core-features)
- [04 — Application Showcase](#04--application-showcase)
- [05 — System Architecture](#05--system-architecture)
- [06 — Dataset Understanding](#06--dataset-understanding)
- [07 — Data Preprocessing and Feature Engineering](#07--data-preprocessing-and-feature-engineering)
- [08 — Machine Learning Methodology](#08--machine-learning-methodology)
- [09 — End-to-End Recommendation Workflow](#09--end-to-end-recommendation-workflow)
- [10 — Technology Stack](#10--technology-stack)
- [11 — Repository Structure](#11--repository-structure)
- [12 — Installation and Execution](#12--installation-and-execution)
- [13 — Model Artifacts and Storage](#13--model-artifacts-and-storage)
- [14 — Results and Output Analysis](#14--results-and-output-analysis)
- [15 — Testing and Validation](#15--testing-and-validation)
- [16 — Current Limitations](#16--current-limitations)
- [17 — Future Enhancements](#17--future-enhancements)
- [18 — Learning Outcomes](#18--learning-outcomes)
- [19 — Author](#19--author)
- [20 — Closing Banner](#20--closing-banner)

---

## 01 — Project Overview

This project implements a **Content-Based Movie Recommendation System** that suggests five similar films for any user-selected movie title. Rather than relying on user-item rating matrices (collaborative filtering), the system analyzes five rich metadata attributes per film—`genres`, `keywords`, `tagline`, `cast`, and `director`—and computes pairwise **Cosine Similarity** over **TF-IDF** feature vectors.

---

## 02 — Problem Statement and Objectives

- **Problem:** Users exploring large movie catalogs face choice overload when searching for films similar in tone, cast, director, or thematic keywords.
- **Objectives:**
  1. Combine heterogeneous movie metadata into a unified textual representation.
  2. Transform text into L2-normalized numerical vectors using `TfidfVectorizer`.
  3. Precompute a `4803 × 4803` pairwise cosine similarity matrix for instant lookup.
  4. Provide a clean **Streamlit** web interface (`app.py`) with fuzzy title matching (`difflib.get_close_matches`).

---

## 03 — Core Features

- **5-Field Metadata Fusion:** Combines `genres`, `keywords`, `tagline`, `cast`, and `director` with empty-string imputation (`fillna('')`).
- **TF-IDF Vectorization:** Generates a `(4803, 17318)` Compressed Sparse Row (CSR) matrix with `124,266` non-zero `float64` entries.
- **Precomputed Cosine Similarity:** Instant O(1) row lookup from `similarity.pkl` (`4803 × 4803`).
- **Fuzzy Title Matching:** Handles minor typos or casing differences via `difflib.get_close_matches(movie_input, movie_titles)`.
- **Input Validation:** Displays `st.warning("Please enter a movie name.")` on empty input and `st.error("Movie not found in database. Please try another title.")` when no close match is found.

---

## 04 — Application Showcase

The existing application screenshot (`screenshots/OUTPUT.png`) is preserved below:

<div align="center">
  <img src="./screenshots/OUTPUT.png" alt="Streamlit Movie Recommendation System Output" width="85%" />
</div>

---

## 05 — System Architecture

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/architecture/system-architecture-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/architecture/system-architecture-light.svg" />
    <img alt="Offline Preprocessing and Online Streamlit Architecture" src="./assets/readme/architecture/system-architecture-dark.svg" width="100%" />
  </picture>
</div>

- **Offline Pipeline (`Movie Recommendation System using Machine Learning with Python.ipynb`):** Loads `movies.csv`, imputes missing values, concatenates the 5 selected features, fits `TfidfVectorizer()`, computes `cosine_similarity(feature_vectors)`, and serializes `movies.pkl` and `similarity.pkl`.
- **Online Inference (`app.py`):** Loads `movies.pkl` and `similarity.pkl`, accepts user input, resolves the closest title via `difflib.get_close_matches`, and returns the top 5 most similar titles (`[1:6]`).

---

## 06 — Dataset Understanding

- **File:** `movies.csv` (`23.43 MB`)
- **Verified Dimensions:** `4,803` rows × `24` columns
- **Columns:** `index`, `budget`, `genres`, `homepage`, `id`, `keywords`, `original_language`, `original_title`, `overview`, `popularity`, `production_companies`, `production_countries`, `release_date`, `revenue`, `runtime`, `spoken_languages`, `status`, `tagline`, `title`, `vote_average`, `vote_count`, `cast`, `crew`, `director`.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/analytics/dataset-similarity-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/analytics/dataset-similarity-light.svg" />
    <img alt="Dataset Missing Values Analysis" src="./assets/readme/analytics/dataset-similarity-dark.svg" width="100%" />
  </picture>
</div>

---

## 07 — Data Preprocessing and Feature Engineering

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/feature-engineering/feature-combination-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/feature-engineering/feature-combination-light.svg" />
    <img alt="Feature Engineering — 5-Field Metadata Combination" src="./assets/readme/feature-engineering/feature-combination-dark.svg" width="100%" />
  </picture>
</div>

1. **Feature Selection:** `['genres', 'keywords', 'tagline', 'cast', 'director']`.
2. **Missing-Value Imputation:** `movies_data[feature] = movies_data[feature].fillna('')`.
3. **String Concatenation:** `combined_features = genres + ' ' + keywords + ' ' + tagline + ' ' + cast + ' ' + director`.

---

## 08 — Machine Learning Methodology

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/workflows/ml-pipeline-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/workflows/ml-pipeline-light.svg" />
    <img alt="Animated Machine Learning Pipeline" src="./assets/readme/workflows/ml-pipeline-dark.svg" width="100%" />
  </picture>
</div>

### TF-IDF Vectorization

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/mathematics/tfidf-math-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/mathematics/tfidf-math-light.svg" />
    <img alt="TF-IDF Mathematical Foundation" src="./assets/readme/mathematics/tfidf-math-dark.svg" width="100%" />
  </picture>
</div>

$$\text{TF-IDF}(t, d) = \text{TF}(t, d) \times \left(\ln\left(\frac{1 + N}{1 + \text{df}(t)}\right) + 1\right)$$

### Cosine Similarity

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/mathematics/cosine-similarity-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/mathematics/cosine-similarity-light.svg" />
    <img alt="Cosine Similarity Vector Geometry" src="./assets/readme/mathematics/cosine-similarity-dark.svg" width="100%" />
  </picture>
</div>

$$\cos(\theta) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \|\mathbf{B}\|}$$

---

## 09 — End-to-End Recommendation Workflow

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/recommendation/ranking-engine-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/recommendation/ranking-engine-light.svg" />
    <img alt="Recommendation Ranking Engine" src="./assets/readme/recommendation/ranking-engine-dark.svg" width="100%" />
  </picture>
</div>

---

## 10 — Technology Stack

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/technology/tech-stack-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/technology/tech-stack-light.svg" />
    <img alt="Technology Stack Ecosystem" src="./assets/readme/technology/tech-stack-dark.svg" width="100%" />
  </picture>
</div>

---

## 11 — Repository Structure

```text
movie-recommendation-system/
├── app.py                                                         # Streamlit web application
├── movies.csv                                                     # 4,803 × 24 movie metadata dataset
├── Movie Recommendation System using Machine Learning with Python.ipynb  # Offline ML pipeline
├── PROJECT_STEPS                                                  # Step-by-step setup guide
├── requirements.txt                                               # Python dependencies
├── README.md                                                      # Project documentation
├── assets/readme/                                                 # Theme-aware SVG visualizations
├── screenshots/
│   └── OUTPUT.png                                                 # Application output screenshot
└── scripts/
    └── generate_readme_assets.py                                  # Deterministic SVG generator
```

---

## 12 — Installation and Execution

Full step-by-step instructions are also documented in `PROJECT_STEPS`.

```powershell
# 1. Create and activate virtual environment (Windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate artifacts (run all cells in the Jupyter notebook) OR download from Google Drive
# 4. Launch Streamlit app
streamlit run app.py
```

---

## 13 — Model Artifacts and Storage

- **`movies.pkl` (`22.70 MB`):** Serialized `pandas.DataFrame` (`4,803 × 24`).
- **`similarity.pkl` (`176.00 MB`):** Serialized `numpy.ndarray` (`4,803 × 4,803`, `float64`).
- **Google Drive Mirror:** [Download Project Artifacts](https://drive.google.com/drive/folders/1bpMTOT-oKuV5QLnTS7ywABhfWzzmGK1Q?usp=sharing)
- **Security Note:** Python `pickle` deserialization can execute arbitrary code. Only load `movies.pkl` and `similarity.pkl` generated locally from the notebook or from a trusted source.

---

## 14 — Results and Output Analysis

Verified recommendations and exact cosine similarity scores extracted from the regenerated artifacts:

| Query Input | Matched Title | #1 (Score) | #2 (Score) | #3 (Score) | #4 (Score) | #5 (Score) |
| --- | --- | --- | --- | --- | --- | --- |
| `Avatar` | `Avatar` | `Alien` (`0.2495`) | `Aliens` (`0.2484`) | `Guardians of the Galaxy` (`0.2451`) | `Star Trek Beyond` (`0.2038`) | `Star Trek Into Darkness` (`0.2012`) |
| `The Dark Knight Rises` | `The Dark Knight Rises` | `Batman Begins` (`0.5661`) | `The Dark Knight` (`0.4739`) | `The Prestige` (`0.2774`) | `Batman Returns` (`0.2400`) | `Interstellar` (`0.2064`) |
| `Inception` | `Inception` | `Treasure Planet` (`0.2014`) | `The Dark Knight Rises` (`0.1978`) | `The Last Samurai` (`0.1834`) | `Don Jon` (`0.1808`) | `Hesher` (`0.1769`) |
| `iron man` *(fuzzy)* | `Iron Man` | `Iron Man 2` (`0.4089`) | `Iron Man 3` (`0.3147`) | `Avengers: Age of Ultron` (`0.2394`) | `The Avengers` (`0.2270`) | `Captain America: Civil War` (`0.2157`) |

---

## 15 — Testing and Validation

- **Artifact Regeneration:** Successfully regenerated `movies.pkl` (`22.70 MB`) and `similarity.pkl` (`176.00 MB`) from `movies.csv` using the exact notebook pipeline.
- **Recommendation & Fuzzy Matching Verification:** Verified `Avatar`, `The Dark Knight Rises`, `Inception`, and `iron man` -> `Iron Man` against `similarity.pkl`.
- **Streamlit Server Startup:** Verified `streamlit run app.py --server.port 8501 --server.headless true` starts cleanly.

---

## 16 — Current Limitations

- **Dense Similarity Matrix:** `similarity.pkl` stores all `4,803 × 4,803` `float64` values (`176.00 MB`), which does not scale to millions of items without sparse or approximate nearest-neighbor indexing.
- **Self-Exclusion via `[1:6]`:** `recommend()` assumes the query movie itself is always at sorted index `0`; duplicate titles or exact `1.0` ties could include the query movie.
- **Metadata-Only Filtering:** No collaborative filtering, user ratings, or release-year weighting.

---

## 17 — Future Enhancements

- Hybrid filtering combining content similarity with user ratings.
- On-demand sparse cosine similarity instead of a dense `176 MB` pickle matrix.
- Movie poster integration via TMDB API and searchable dropdowns.

---

## 18 — Learning Outcomes

- End-to-end NLP feature engineering (`fillna`, string fusion, `TfidfVectorizer`).
- Vector-space similarity modeling (`cosine_similarity`) and sparse matrix representations.
- Fuzzy string matching (`difflib`) and interactive ML deployment with **Streamlit**.

---

## 19 — Author

**Shriram Narayanan** — [GitHub @Shriram0029](https://github.com/Shriram0029)

---

## 20 — Closing Banner

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/footer/closing-banner-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/readme/footer/closing-banner-light.svg" />
    <img alt="Movie Recommendation System Footer" src="./assets/readme/footer/closing-banner-dark.svg" width="100%" />
  </picture>
</div>
