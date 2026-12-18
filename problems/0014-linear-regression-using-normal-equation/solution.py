import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    X = np.array(X)
    y = np.array(y)
    Xt =X.T
    return np.round((Xt@y) @ np.linalg.inv(Xt@X), 4).tolist()
    