import numpy as np
import matplotlib.pyplot as plt


class InputError(Exception):
    """Raised when user enters invalid input."""
    pass


# Safe Input Helpers
def read_positive(message, allow_zero=True):
    """Reads a valid float and ensures it meets positivity rules."""
    raw = input(message).strip()
    try:
        value = float(raw)
    except:
        raise InputError(f"Invalid number: '{raw}'")

    if allow_zero:
        if value < 0:
            raise InputError("Value must be >= 0.")
    else:
        if value <= 0:
            raise InputError("Value must be > 0.")
    return value


def read_float(message):
    """General float reader."""
    raw = input(message).strip()
    try:
        return float(raw)
    except:
        raise InputError(f"Invalid number: '{raw}'")



# Transformation Matrices

def translate(p, tx, ty):
    M = np.array([[1, 0, tx],
                  [0, 1, ty],
                  [0, 0, 1]])
    return M @ p


def scale(p, sx, sy):
    M = np.array([[sx, 0, 0],
                  [0, sy, 0],
                  [0, 0, 1]])
    return M @ p


def rotate(p, angle):
    r = np.deg2rad(angle)
    M = np.array([[np.cos(r), -np.sin(r), 0],
                  [np.sin(r),  np.cos(r), 0],
                  [0, 0, 1]])
    return M @ p


def reflect(p, axis):
    matrices = {
        "x": np.array([[1, 0, 0],
                       [0, -1, 0],
                       [0,  0, 1]]),
        "y": np.array([[-1, 0, 0],
                       [0,  1, 0],
                       [0,  0, 1]]),
        "origin": np.array([[-1, 0, 0],
                            [0, -1, 0],
                            [0,  0, 1]])
    }

    if axis not in matrices:
        raise InputError("Axis must be 'x', 'y', or 'origin'.")
    return matrices[axis] @ p


def shear(p, shx, shy):
    M = np.array([[1, shx, 0],
                  [shy, 1, 0],
                  [0, 0, 1]])
    return M @ p



def close_polygon(pts):
    """Ensures last point = first point for proper drawing."""
    if not np.array_equal(pts[:, 0], pts[:, -1]):
        return np.hstack([pts, pts[:, 0].reshape(3, 1)])
    return pts



points = np.array([
    [0, 4, 2, 0],   # X
    [0, 0, 3, 0],   # Y
    [1, 1, 1, 1]    # Homogeneous
])

points = close_polygon(points)



print("\n=== 2D TRIANGLE TRANSFORMATION ===")
print("1 - Translate")
print("2 - Scale")
print("3 - Rotate")
print("4 - Reflect")
print("5 - Shear\n")

new = None
# title = ""
# color = "blue"

try:
    choice = int(input("Enter choice (1-5): "))

    if choice == 1:
        tx = read_float("tx: ")
        ty = read_float("ty: ")
        new = translate(points, tx, ty)
        title, color = f"Translation ({tx},{ty})", "red"

   
    elif choice == 2:
        sx = read_positive("sx (>=0): ")
        sy = read_positive("sy (>=0): ")
        new = scale(points, sx, sy)
        title, color = f"Scaling ({sx},{sy})", "green"


    elif choice == 3:
        angle = read_float("Angle (degrees): ")
        new = rotate(points, angle)
        title, color = f"Rotation {angle}°", "blue"

  
    elif choice == 4:
        axis = input("Axis (x/y/origin): ").strip().lower()
        new = reflect(points, axis)
        title, color = f"Reflection ({axis})", "purple"


    elif choice == 5:
        shx = read_float("shx: ")
        shy = read_float("shy: ")
        new = shear(points, shx, shy)
        title, color = f"Shear ({shx},{shy})", "orange"

    else:
        raise InputError("Invalid menu option. Choose between 1–5.")

except Exception as e:
    print("\nError:", e)
    exit()


# If no transformation happened, exit safely
if new is None:
    print("No transformation applied.")
    exit()


new = close_polygon(new)


plt.figure(figsize=(6, 6))

# Original shape
plt.plot(points[0], points[1], "ko-", label="Original Triangle")
plt.fill(points[0], points[1], "lightgray", alpha=0.5)

# Transformed shape
plt.plot(new[0], new[1], "o-", color=color, label=title)
plt.fill(new[0], new[1], color, alpha=0.3)

plt.title(title)
plt.axis("equal")
plt.grid(True)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend()
plt.show()
