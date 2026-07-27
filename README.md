(# Gastech — Interactive Fraud / Transaction Visual Analytics)

Simple Dash-based web app for investigating credit-card and loyalty-card transactions with geospatial analysis and interactive visualizations.

## Quick Start

- Requirements: Python 3.8+ and the packages listed below.
- From the project root, create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install dash dash-bootstrap-components pandas plotly geopandas folium numpy
```

- Launch the app:

```powershell
python gastech_app.py
```

- Open a browser at: http://localhost:8080

## Data

- The app expects preprocessed data under `data/prepared_data/` (this repo includes pickle and JSON artifacts used by the app).
- If you need to regenerate the prepared datasets, see `data/data_preprocessing.ipynb`.

## Files of interest

- `gastech_app.py` — application entrypoint (Dash app).
- `callbacks.py` — Dash callbacks wiring and plot logic.
- `utils.py` — data loading helpers and plotting utilities.
- `components/` — page layout components used by the app.

## Notes

- On Windows, installing `geopandas` may require additional system dependencies (GDAL/Fiona). If you run into issues, consider using a conda environment:

```powershell
conda create -n gastech python=3.9
conda activate gastech
conda install -c conda-forge geopandas folium
pip install dash dash-bootstrap-components plotly pandas numpy
```

![alt text](image.png)