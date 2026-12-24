import os                                        # to create folders
import joblib                                    # to save Python objects to a file
import numpy as np                               # for the log function
import pandas as pd                              # to work with tables
from sklearn.impute import SimpleImputer         # fills missing values
from sklearn.pipeline import Pipeline            # runs steps in order
from sklearn.preprocessing import StandardScaler # puts columns on the same scale
from src.logger import logger
from src.exception import CustomException


def transform_data():
    try:
        train = pd.read_csv("data/train.csv").sort_values("year")   # oldest first
        test = pd.read_csv("data/test.csv").sort_values("year")

        for df in (train, test):                        # same change to both tables
            # log shrinks the huge gap between poor and rich countries
            df["gdp_per_capita"] = np.log(df["gdp_per_capita"])

        # not inputs: name, year, the answer, and the 60% empty column
        drop = ["country", "year", "target", "research_spending"]
        X_train = train.drop(columns=drop)              # inputs
        y_train = train["target"]                       # answers
        X_test = test.drop(columns=drop)
        y_test = test["target"]

        preprocessor = Pipeline([
            ("impute", SimpleImputer(strategy="median")),   # gaps -> middle value
            ("scale", StandardScaler()),                    # mean 0, spread 1
        ])
        X_train = preprocessor.fit_transform(X_train)   # learn from train, then apply
        X_test = preprocessor.transform(X_test)         # only apply, so no leakage

        os.makedirs("artifacts", exist_ok=True)         # folder for saved objects
        joblib.dump(preprocessor, "artifacts/preprocessor.pkl")   # reused by the UI
        logger.info(f"Transformed: train {X_train.shape}, test {X_test.shape}")
        return X_train, y_train, X_test, y_test         # training will use these
    except Exception as e:
        logger.error(CustomException(e))
        raise


if __name__ == "__main__":     # runs only when you run this file directly
    transform_data()