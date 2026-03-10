# Dataset Insights API

API service for exploring and analyzing datasets.

Users can upload CSV files and access analytics such as summary statistics, correlations, missing values, and dataset structure.

---

## Features

Upload CSV datasets

Analyze dataset structure

View missing data

Compute correlations

Explore unique values

Retrieve top values in columns

---

## Tech Stack

Python

FastAPI

Pandas

Uvicorn

---

## Run the API

pip install -r requirements.txt

uvicorn main:app --reload

---

#  Endpoints

POST /upload

Upload dataset.

GET /analyze

Dataset summary statistics.

GET /missing-data

Missing values per column.

GET /correlation

Correlation matrix.

GET /top-values/{column}

Most common values in column.

GET /dataset-info

Dataset structure information.

GET /unique-values/{column}

Unique values for column.

