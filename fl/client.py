"""Один клиент учит логистическую регрессию только на своей доле строк."""
from sklearn.linear_model import LogisticRegression


def fit_local(x, y):
    model = LogisticRegression(max_iter=300).fit(x, y)
    return model.coef_[0], float(model.intercept_[0])
