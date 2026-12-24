import joblib                      # to load saved objects
import numpy as np                 # for log
import pandas as pd                # to work with tables
from src.logger import logger
from src.exception import CustomException


def rank_countries():
    try:
        preprocessor = joblib.load("artifacts/preprocessor.pkl")
        model = joblib.load("artifacts/model.pkl")
        cols = list(preprocessor.feature_names_in_)     # the 11 input columns

        df = pd.read_csv("data/world_clean.csv").sort_values(["country", "year"])
        # 2025 has gaps: reuse each country's last value, up to 3 years old
        df[cols] = df.groupby("country")[cols].ffill(limit=3)
        latest = df[df["year"] == df["year"].max()]     # one row per country
        # skip countries with no growth or investment data
        latest = latest.dropna(subset=["gdp_growth", "investment"]).copy()

        latest["gdp_per_capita"] = np.log(latest["gdp_per_capita"])   # same as training
        X = preprocessor.transform(latest[cols])        # fill and scale
        latest["predicted_growth"] = model.predict(X)

        ranking = latest[["country", "predicted_growth"]]
        ranking = ranking.sort_values("predicted_growth", ascending=False)   # fastest first
        ranking = ranking.reset_index(drop=True)
        ranking.index += 1                              # rank starts at 1
        ranking.to_csv("artifacts/ranking.csv", index_label="rank")
        return ranking
    except Exception as e:
        logger.error(CustomException(e))
        raise


if __name__ == "__main__":
    ranking = rank_countries()
    print(ranking.head(5).round(2))                     # top 5
    print(ranking[ranking["country"] == "India"].round(2))   # India's rank