import tensorflow as tf
import pandas as pd

def train_deep_model(df):

    df = pd.get_dummies(df, drop_first=True)

    X = df.drop("math_score", axis=1).values
    y = df["math_score"].values

    model = tf.keras.Sequential([
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dense(32, activation='relu'),
        tf.keras.layers.Dense(1)
    ])

    model.compile(optimizer='adam', loss='mse', metrics=['mae'])

    model.fit(X, y, epochs=20, verbose=0)

    model.save("model/deep_model.h5")

    return "Deep model trained"