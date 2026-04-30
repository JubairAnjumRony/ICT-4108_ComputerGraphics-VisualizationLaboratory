import numpy as np
import matplotlib.pyplot as plt

# -------------------------------------------------
# Custom Error for Input Handling
# -------------------------------------------------
class InputError(Exception):
    """Raised when user enters invalid input."""
    pass


# -------------------------------------------------
# Core Math Functions
# -------------------------------------------------

def to_homogeneous(points):
    """Convert Nx2 points to Nx3 homogeneous coordinates."""
    ones = np.ones((points.shape[0], 1))
    return np.hstack([points, ones])


def apply_transform(points, matrix):
    """Apply 3x3 transformation matrix to Nx2 points."""
    try:
        H = to_homogeneous(points)
        result = H @ matrix.T
        return result[:, :2]
    except Exception as e:
        raise ValueError(f"Transformation failed: {e}")


# def close_polygon(points):
#     """Close the polygon if last point != first."""
#     if np.array_equal(points[0], points[-1]):
#         return points
#     return np.vstack([points, points[0]])


# -------------------------------------------------
# Transformation Matrices
# -------------------------------------------------

def translate(tx, ty):
    return np.array([
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ])


def scale(sx, sy):
    return np.array([
        [sx, 0,  0],
        [0,  sy, 0],
        [0,  0,  1]
    ])


def rotate(deg):
    rad = np.radians(deg)
    c, s = np.cos(rad), np.sin(rad)
    return np.array([
        [c, -s, 0],
        [s,  c, 0],
        [0,  0, 1]
    ])


def shear(shx, shy):
    return np.array([
        [1,  shx, 0],
        [shy, 1,  0],
        [0,  0,   1]
    ])


def reflect(axis):
    if axis == 'x':
        return np.array([[1, 0, 0],
                         [0, -1, 0],
                         [0, 0, 1]])
    elif axis == 'y':
        return np.array([[-1, 0, 0],
                         [0, 1, 0],
                         [0, 0, 1]])
    elif axis == 'origin':
        return np.array([[-1, 0, 0],
                         [0, -1, 0],
                         [0, 0, 1]])
    else:
        raise InputError("Axis must be 'x', 'y', or 'origin'.")


# -------------------------------------------------
# Input Helper Functions (With Exception Handling)
# -------------------------------------------------

def read_float(message):
    """Reads a float safely."""
    value = input(message).strip()
    try:
        return float(value)
    except:
        raise InputError(f"Invalid number: '{value}'")


def read_choice(message, valid):
    """Reads a valid string option."""
    value = input(message).strip().lower()
    if value not in valid:
        raise InputError(f"Invalid choice '{value}'. Must be one of: {valid}")
    return value


def read_positive(message, allow_zero=True):
    """Reads a positive float (or zero)."""
    value = read_float(message)
    if allow_zero and value < 0:
        raise InputError("Value must be >= 0.")
    if not allow_zero and value <= 0:
        raise InputError("Value must be > 0.")
    return value


# -------------------------------------------------
# Plotting Function
# -------------------------------------------------

def plot_shape(ax, points, title, color):
    """Plot polygon on subplot."""
    x, y = points[:, 0], points[:, 1]
    ax.plot(x, y, color=color, marker='o', label=title)
    ax.fill(x, y, color=color, alpha=0.2)
    ax.set_aspect('equal')
    ax.grid(True)
    ax.legend()
    ax.set_title(title)


# -------------------------------------------------
# Main Program
# -------------------------------------------------

def main():
    # Base object (Triangle)
    # obj = close_polygon(np.array([[2, 1], [5, 1], [3.5, 4]]))
    obj = (np.array([[2, 1], [5, 1], [3.5, 4]]))

    steps = [("Original Object", obj, "black")]

    print("\nAvailable transformations:")
    print("translation, scaling, rotation, shearing, reflection")
    print("Type 'done' to finish\n")

    try:
        while True:
            command = input("Choose transformation (or 'done'): ").strip().lower()

            if command == "done":
                break

            if command == "translation":
                tx = read_float("Enter tx: ")
                ty = read_float("Enter ty: ")
                M = translate(tx, ty)
                color = "red"

            elif command == "scaling":
                sx = read_positive("Enter sx (>=0): ")
                sy = read_positive("Enter sy (>=0): ")
                M = scale(sx, sy)
                color = "green"

            elif command == "rotation":
                angle = read_float("Enter angle (degrees): ")
                M = rotate(angle)
                color = "blue"

            elif command == "shearing":
                shx = read_float("Enter shx: ")
                shy = read_float("Enter shy: ")
                M = shear(shx, shy)
                color = "purple"

            elif command == "reflection":
                axis = read_choice("Axis (x, y, origin): ", {"x", "y", "origin"})
                M = reflect(axis)
                color = "orange"

            else:
                print("Unknown command.")
                continue

            # Apply transformation
            # obj = close_polygon(apply_transform(obj, M))
            obj = apply_transform(obj, M)
            steps.append((command.capitalize(), obj, color))

        # Plot all results
        rows = (len(steps) + 1) // 2
        fig, axes = plt.subplots(rows, 2, figsize=(12, 5 * rows))
        axes = axes.flatten()

        for i, (title, shape, color) in enumerate(steps):
            plot_shape(axes[i], shape, title, color)

        # Remove unused plots
        for j in range(len(steps), len(axes)):
            fig.delaxes(axes[j])

        plt.tight_layout()
        plt.show()

    except InputError as e:
        print(f"\nInput error: {e}")

    except ValueError as e:
        print(f"\nValue error: {e}")

    except Exception as e:
        print(f"\nUnexpected error: {e}")


if __name__ == "__main__":
    main()
