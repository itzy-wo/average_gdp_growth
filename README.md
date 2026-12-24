# Which Country Will Grow Fastest?

Predicts each country's average GDP growth over the next 5 years
using World Bank data (2000-2025).

## Run
```
pip install -r requirements.txt
python download.py
python -m src.data_ingestion
python -m src.model_training
python -m streamlit run app.py
```

## Method
- Target: average GDP growth of the next 5 years
- Split: train 2000-2013, test 2018-2020 (no data leakage)
- Median imputing, scaling, log of GDP per capita
- Time-based cross-validation; best model chosen by RMSE

## Cross-validation results
| Model | MAE | RMSE | R2 |
|---|---|---|---|
| SVR | 2.081 | 3.110 | 0.005 |
| Linear Regression | 2.063 | 3.114 | -0.001 |
| Random Forest | 2.080 | 3.193 | -0.056 |
| XGBoost | 2.140 | 3.208 | -0.069 |
| Baseline | 2.439 | 3.342 | -0.148 |
| Decision Tree | 2.450 | 3.727 | -0.435 |

## Test results (SVR)
MAE 2.034, RMSE 3.621, R2 0.011 (baseline: MAE 2.287, RMSE 3.717)

## Limitations
- R2 is near 0, so rankings are rough estimates.
- The model does not know about wars or political crises.

## Screenshot
![App](assets/app.png)