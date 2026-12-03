# vraagvoorspelling-verse-producten

Dagverkoop van bakkerijproducten voorspellen op [Store Sales - Time Series Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting/data) (`BREAD/BAKERY`).

## Notebooks
- `01-lineaire-regressie.ipynb`: verkenning, opschoning en multivariate lineaire regressie
- `02-neuraal-netwerk.ipynb`: neuraal netwerk in Keras met winkelnummer en weekdag
- `03-tijdssplit-en-modelvergelijking.ipynb`: tijdgebaseerde split (train t/m 2016, test 2017) met baseline, lineaire regressie, Random Forest en XGBoost

## Zelf draaien
```bash
pip install -r requirements.txt
```
Download `train.csv`, `stores.csv` en `holidays_events.csv` van Kaggle en zet ze in `data/`. Voor `02-neuraal-netwerk.ipynb` is daarnaast `tensorflow`/`keras` nodig.
