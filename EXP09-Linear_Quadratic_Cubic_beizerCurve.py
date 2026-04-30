import numpy as np
import matplotlib.pyplot as plt
import math

class InputError(Exception):
    pass

def bezier(points, steps=100):
    curve = []
    n = len(points) - 1

    for t in np.linspace(0, 1, steps):
        p = np.zeros(2)
        for i in range(n + 1):
            coeff = np.math.comb(n, i) * (1 - t)**(n - i) * t**i
            p += coeff * points[i]
        curve.append(p)

    return np.array(curve)


try:
    # Change number of points to test Linear(2), Quadratic(3), Cubic(4)
    control_points = np.array([[0, 0], [2, 4], [4, 0], [6, 3]])

    curve = bezier(control_points)

    plt.plot(control_points[:,0], control_points[:,1], 'ko--', label="Control Polygon")
    plt.plot(curve[:,0], curve[:,1], 'r', label="Bezier Curve")

    plt.axis("equal")
    plt.grid(True)
    plt.legend()
    plt.title("Bezier Curve using Blending Functions")
    plt.show()

except Exception as e:
    print("Error:", e)
