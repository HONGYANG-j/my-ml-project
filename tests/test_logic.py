# tests/test_logic.py
from sklearn.ensemble import RandomForestClassifier
import numpy as np


def test_model_training_and_prediction():
    # 1. Create a tiny "dummy" dataset (10 rows, 4 features)
    X = np.random.rand(10, 4)
    y = np.random.randint(0, 2, 10)  # Binary target: 0 or 1

    # 2. Initialize a small Random Forest model
    model = RandomForestClassifier(n_estimators=5)

    # 3. Train the model (The actual "Smoke Test")
    model.fit(X, y)

    # 4. Make a prediction on brand new data
    test_data = np.random.rand(1, 4)
    prediction = model.predict(test_data)

    # 5. Check if the output shape and type makes sense!
    assert len(prediction) == 1, "Alert: Model did not output exactly one prediction!"
    assert prediction[0] in [0, 1], "Alert: Model output an invalid class!"
