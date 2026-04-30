import matplotlib.pyplot as plt

class InputError(Exception):
    pass

def liang_barsky(x1, y1, x2, y2, xmin, ymin, xmax, ymax):
    dx = x2 - x1
    dy = y2 - y1

    p = [-dx, dx, -dy, dy]
    q = [x1 - xmin, xmax - x1, y1 - ymin, ymax - y1]

    u1, u2 = 0.0, 1.0

    for pi, qi in zip(p, q):
        if pi == 0:
            if qi < 0:
                return None
        else:
            u = qi / pi
            if pi < 0:
                u1 = max(u1, u)
            else:
                u2 = min(u2, u)

    if u1 > u2:
        return None

    return (x1 + u1 * dx, y1 + u1 * dy,
            x1 + u2 * dx, y1 + u2 * dy)


try:
    xmin, ymin, xmax, ymax = 10, 10, 200, 200
    x1, y1, x2, y2 = 50, 250, 250, 50

    clipped = liang_barsky(x1, y1, x2, y2, xmin, ymin, xmax, ymax)

    plt.plot([xmin, xmax, xmax, xmin, xmin],
             [ymin, ymin, ymax, ymax, ymin], 'k-')

    plt.plot([x1, x2], [y1, y2], 'r--', label="Original")

    if clipped:
        plt.plot([clipped[0], clipped[2]],
                 [clipped[1], clipped[3]], 'g-', label="Clipped")

    plt.axis("equal")
    plt.grid(True)
    plt.legend()
    plt.title("Liang–Barsky Line Clipping")
    plt.show()

except Exception as e:
    print("Error:", e)
