"""Усреднение коэффициентов трёх клиентов. Данные клиентов наружу не выходят."""


def fedavg(coefs, intercepts):
    import numpy as np
    return np.mean(coefs, axis=0), float(np.mean(intercepts))
