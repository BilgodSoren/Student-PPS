import pickle
import pandas as pd

def predict_student(input_data):

    model = pickle.load(open("model/model.pkl", "rb"))
    columns = pickle.load(open("model/columns.pkl", "rb"))

    df = pd.DataFrame([input_data])
    df = pd.get_dummies(df)

    df = df.reindex(columns=columns, fill_value=0)

    prediction = model.predict(df)[0]

    return round(prediction, 2)