# Liver Disease Prediction

Predict liver disease in patients using supervised machine learning on the Indian Liver Patient dataset.

## Project overview

This repository predicts whether a patient has liver disease using clinical and demographic features. The main workflow covers:

- exploring and cleaning the data
- imputing missing values
- transforming and scaling features
- training and evaluating classification models
- comparing model performance against a naive baseline
- visualizing results with `visuals.py`

## Dataset

The dataset contains 583 patient records collected from the North East region of Andhra Pradesh, India.
The target column is `Dataset`, where:

- `1` = patient has liver disease
- `2` = patient does not have liver disease

Patient statistics:

- 416 records with liver disease
- 167 records without liver disease
- 441 male records
- 142 female records
- age values above 89 are recorded as `90`

## Features

- `Age`
- `Gender`
- `Total_Bilirubin`
- `Direct_Bilirubin`
- `Alkaline_Phosphotase`
- `Alamine_Aminotransferase`
- `Aspartate_Aminotransferase`
- `Total_Protiens`
- `Albumin`
- `Albumin_and_Globulin_Ratio`
- `Dataset` (label)

## Files

- `liver_patient_records.ipynb` - primary Jupyter notebook with data analysis, preprocessing, model training, and visualization steps
- `indian_liver_patient.csv` - raw dataset
- `visuals.py` - helper visualization functions used by the notebook
- `check_data.py` - diagnostic script for verifying preprocessing and missing values

## Requirements

Recommended Python version: `3.6+` (the project currently runs in a Python 3.11 virtual environment).

Required Python packages:

- `numpy`
- `pandas`
- `matplotlib`
- `scikit-learn`
- `seaborn`
- `nbconvert`
- `notebook`
- `ipykernel`

## Setup

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install numpy pandas matplotlib scikit-learn seaborn nbconvert notebook ipykernel
```

## Run

Open `liver_patient_records.ipynb` in Jupyter Notebook or execute it from the command line:

```bash
.venv\Scripts\python.exe -m nbconvert --to notebook --execute "liver_patient_records.ipynb" --output executed_notebook.ipynb
```

To run the diagnostic script:

```bash
.venv\Scripts\python.exe check_data.py
```

## Notes

- `visuals.py` is required by the notebook for plotting model performance and feature importances.
- The notebook includes data cleaning and uses median imputation for missing `Albumin_and_Globulin_Ratio` values.
- `executed_notebook.ipynb` is created after successful notebook execution.
