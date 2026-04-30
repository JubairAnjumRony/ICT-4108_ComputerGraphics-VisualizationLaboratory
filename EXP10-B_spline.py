import numpy as np
import matplotlib.pyplot as plt

class InputError(Exception):
    pass

def basis(i, k, t, knots):
    if k == 0:
        return 1 if knots[i] <= t < knots[i+1] else 0
    d1 = knots[i+k] - knots[i]
    d2 = knots[i+k+1] - knots[i+1]

    term1 = ((t - knots[i]) / d1) * basis(i, k-1, t, knots) if d1 else 0
    term2 = ((knots[i+k+1] - t) / d2) * basis(i+1, k-1, t, knots) if d2 else 0

    return term1 + term2


def bspline(control_points, degree, knots, steps=100):
    curve = []
    t_min = knots[degree]
    t_max = knots[-degree-1]

    for t in np.linspace(t_min, t_max, steps):
        point = np.zeros(2)
        for i in range(len(control_points)):
            point += basis(i, degree, t, knots) * control_points[i]
        curve.append(point)

    return np.array(curve)


try:
    control_points = np.array([[0,0], [2,4], [4,4], [6,0], [8,3]])
    degree = 3
    knots = [0,0,0,0,1,2,3,3,3,3]

    curve = bspline(control_points, degree, knots)

    plt.plot(control_points[:,0], control_points[:,1], 'ko--', label="Control Polygon")
    plt.plot(curve[:,0], curve[:,1], 'r', label="B-Spline Curve")

    plt.axis("equal")
    plt.grid(True)
    plt.legend()
    plt.title("B-Spline Curve")
    plt.show()

except Exception as e:
    print("Error:", e)
