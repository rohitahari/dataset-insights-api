from fastapi import FastAPI, UploadFile, File
import pandas as pd
import io

app = FastAPI()

df_storage = None


@app.get("/")
def home():
    return {"message": "Dataset Insights API running"}


@app.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    global df_storage

    contents = await file.read()
    df_storage = pd.read_csv(io.StringIO(contents.decode("utf-8")))

    return {
        "message": "Dataset uploaded",
        "rows": len(df_storage),
        "columns": list(df_storage.columns)
    }


@app.get("/analyze")
def analyze_dataset():
    if df_storage is None:
        return {"error": "No dataset uploaded"}

    return {
        "rows": len(df_storage),
        "columns": list(df_storage.columns),
        "summary": df_storage.describe().to_dict()
    }


@app.get("/missing-data")
def missing_data():
    if df_storage is None:
        return {"error": "No dataset uploaded"}

    return df_storage.isnull().sum().to_dict()


@app.get("/correlation")
def correlation():
    if df_storage is None:
        return {"error": "No dataset uploaded"}

    return df_storage.corr(numeric_only=True).to_dict()


@app.get("/top-values/{column}")
def top_values(column: str):
    if df_storage is None:
        return {"error": "No dataset uploaded"}

    if column not in df_storage.columns:
        return {"error": "Column not found"}

    return df_storage[column].value_counts().head(10).to_dict()
@app.get("/dataset-info")
def dataset_info():

    if df_storage is None:
        return {"error": "No dataset uploaded"}

    return {
        "rows": len(df_storage),
        "columns": list(df_storage.columns),
        "data_types": df_storage.dtypes.astype(str).to_dict()
    }
@app.get("/unique-values/{column}")
def unique_values(column: str):

    if df_storage is None:
        return {"error": "No dataset uploaded"}

    if column not in df_storage.columns:
        return {"error": "Column not found"}

    return df_storage[column].unique().tolist()
