import joblib                                  # to save the best model
import pandas as pd                            # to work with tables
from sklearn.dummy import DummyRegressor       # baseline: always predicts the average
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, root_mean_squared_error, r2_score
from sklearn.model_selection import cross_validate   # trains and scores on each fold
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor
from src.data_transformation import transform_data
from src.logger import logger
from src.exception import CustomException

try:
    X_train, y_train, X_test, y_test = transform_data()

    # the year of each training row, in the same order as X_train
    years = pd.read_csv("data/train.csv")["year"].loc[y_train.index].to_numpy()

    # 5 folds: validate on year v, train only on years at least 5 earlier
    folds = [((years <= v - 5).nonzero()[0], (years == v).nonzero()[0])
             for v in range(2009, 2014)]

    models = {
        "Baseline": DummyRegressor(),
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(max_depth=5, random_state=42),
        "Random Forest": RandomForestRegressor(n_estimators=200, max_depth=8, random_state=42),
        "SVR": SVR(C=1.0),
        "XGBoost": XGBRegressor(n_estimators=200, max_depth=3,
                                learning_rate=0.05, random_state=42),
    }

    scoring = ["neg_mean_absolute_error", "neg_root_mean_squared_error", "r2"]
    results = []                                          # one row of scores per model
    for name, model in models.items():                    # one model at a time
        s = cross_validate(model, X_train, y_train, cv=folds, scoring=scoring)
        results.append({
            "model": name,
            # minus sign: sklearn reports errors as negative numbers
            "MAE": -s["test_neg_mean_absolute_error"].mean(),
            "RMSE": -s["test_neg_root_mean_squared_error"].mean(),
            "R2": s["test_r2"].mean(),
        })

    results = pd.DataFrame(results).sort_values("RMSE")   # lowest error first
    print(results.round(3).to_string(index=False))
    results.to_csv("artifacts/results.csv", index=False)

    # pick the best real model (not the baseline), train it on all training data
    best_name = results[results["model"] != "Baseline"].iloc[0]["model"]
    best = models[best_name].fit(X_train, y_train)
    pred = best.predict(X_test)                           # predict unseen years
    logger.info(f"Best: {best_name} | Test MAE {mean_absolute_error(y_test, pred):.3f}, "
                f"RMSE {root_mean_squared_error(y_test, pred):.3f}, "
                f"R2 {r2_score(y_test, pred):.3f}")
    base = DummyRegressor().fit(X_train, y_train)    # learns only the average
    base_pred = base.predict(X_test)                 # same guess for every row
    logger.info(f"Baseline | Test MAE {mean_absolute_error(y_test, base_pred):.3f}, "
                f"RMSE {root_mean_squared_error(y_test, base_pred):.3f}")
    joblib.dump(best, "artifacts/model.pkl")              # saved for the UI
except Exception as e:
    logger.error(CustomException(e))
    raise
