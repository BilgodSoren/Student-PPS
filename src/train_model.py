import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

def train_models(df):

    df = pd.get_dummies(df, drop_first=True)

    X = df.drop("math_score", axis=1)
    y = df["math_score"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    models = {
        "LinearRegression": LinearRegression(),
        "RandomForest": RandomForestRegressor()
    }

    results = {}

    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        score = r2_score(y_test, pred)

        results[name] = score

        pickle.dump(model, open(f"model/{name}.pkl", "wb"))

    pickle.dump(X.columns.tolist(), open("model/columns.pkl", "wb"))

    return results



























# import pandas as pd
# import os
# import pickle

# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import r2_score

# # def train_model(df):
# def train_model(df):

#     df = pd.get_dummies(df, drop_first=True)

#     if "math_score" not in df.columns:
#         raise Exception("Target column 'math_score' not found!")

#     X = df.drop("math_score", axis=1)
#     y = df["math_score"]

#     X_train, X_test, y_train, y_test = train_test_split(
#         X, y, test_size=0.2, random_state=42
#     )

#     model = LinearRegression()
#     model.fit(X_train, y_train)

#     y_pred = model.predict(X_test)
#     r2 = r2_score(y_test, y_pred)

#     os.makedirs("model", exist_ok=True)

#     pickle.dump(model, open("model/model.pkl", "wb"))
#     pickle.dump(X.columns.tolist(), open("model/columns.pkl", "wb"))

#     return round(r2, 4)











# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# import pickle

# def train_model(data_path):
#     df = pd.read_csv(data_path)

#     # Convert categorical to numeric
#     df = pd.get_dummies(df, drop_first=True)

#     X = df.drop("math_score", axis=1)
#     y = df["math_score"]

#     X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

#     model = LinearRegression()
#     model.fit(X_train, y_train)

#     with open("model/model.pkl", "wb") as f:
#         pickle.dump(model, f)

#     return "Model trained successfully!"


























