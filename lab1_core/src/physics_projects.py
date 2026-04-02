import numpy as np

WIEN_ROOT_REFERENCE = 4.96511423174427604

def wien_displacement_equation(x: float) -> float:
    return 5.0 * (1.0 - np.exp(-x)) - x


def wien_displacement_derivative(x: float) -> float:
    return 5.0 * np.exp(-x) - 1.0


def wien_displacement_second_derivative(x: float) -> float:
    return -5.0 * np.exp(-x)
