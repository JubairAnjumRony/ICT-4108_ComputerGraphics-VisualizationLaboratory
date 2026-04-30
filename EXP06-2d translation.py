# import numpy as np
# import matplotlib.pyplot as plt

# # ----------------------------
# # Utility Functions
# # ----------------------------

# def plot_shape(ax, points, label, color):
#     """Plot a closed polygon shape on a given axis."""
#     x = points[:, 0]
#     y = points[:, 1]
#     ax.plot(x, y, color=color, marker='o', label=label)
#     ax.fill(x, y, color=color, alpha=0.2)
#     ax.set_aspect('equal')
#     ax.grid(True)
#     ax.legend()

# def add_homogeneous(points):
#     """Convert Nx2 points to Nx3 homogeneous coordinates."""
#     ones = np.ones((points.shape[0], 1))
#     return np.hstack([points, ones])

# def apply_transform(points, matrix):
#     """Apply transformation matrix to points."""
#     homogeneous = add_homogeneous(points)
#     transformed = homogeneous @ matrix.T
#     return transformed[:, :2]

# # ----------------------------
# # Transformation Matrices
# # ----------------------------

# def translation(tx, ty):
#     return np.array([
#         [1, 0, tx],
#         [0, 1, ty],
#         [0, 0, 1]
#     ])

# def scaling(sx, sy):
#     return np.array([
#         [sx, 0,  0],
#         [0,  sy, 0],
#         [0,  0,  1]
#     ])

# def rotation(angle_deg):
#     rad = np.radians(angle_deg)
#     return np.array([
#         [np.cos(rad), -np.sin(rad), 0],
#         [np.sin(rad),  np.cos(rad), 0],
#         [0, 0, 1]
#     ])

# def shearing(shx, shy):
#     return np.array([
#         [1, shx, 0],
#         [shy, 1, 0],
#         [0, 0, 1]
#     ])

# def reflection(axis):
#     if axis == 'x':
#         return np.array([[1, 0, 0],
#                          [0, -1, 0],
#                          [0, 0, 1]])
#     elif axis == 'y':
#         return np.array([[-1, 0, 0],
#                          [0, 1, 0],
#                          [0, 0, 1]])
#     elif axis == 'origin':
#         return np.array([[-1, 0, 0],
#                          [0, -1, 0],
#                          [0, 0, 1]])
#     else:
#         raise ValueError("Axis must be 'x', 'y', or 'origin'")


# # ----------------------------
# # Main Program
# # ----------------------------

# # Example object (Triangle)
# object_points = np.array([
#     [2, 1],
#     [5, 1],
#     [3.5, 4],
#     [2, 1]      # Closing the shape
# ])

# # Apply transformations
# translated = apply_transform(object_points, translation(3, 2))
# scaled = apply_transform(object_points, scaling(1.5, 0.5))
# rotated = apply_transform(object_points, rotation(45))
# sheared = apply_transform(object_points, shearing(1, 0.2))
# reflected = apply_transform(object_points, reflection('x'))

# # ----------------------------
# # Create Subplots
# # ----------------------------

# fig, axes = plt.subplots(3, 2, figsize=(12, 12))
# axes = axes.flatten()

# # 1. Original
# # axes[0].set_title('2D transormation')
# plot_shape(axes[0], object_points, "Original Object", "black")
# axes[0].set_title("Original Object")

# # 2. Translated
# plot_shape(axes[1], translated, "Translated", "red")
# axes[1].set_title("Translation")

# # 3. Scaling
# plot_shape(axes[2], scaled, "Scaled", "green")
# axes[2].set_title("Scaling")

# # 4. Rotation
# plot_shape(axes[3], rotated, "Rotated", "blue")
# axes[3].set_title("Rotation 45°")

# # 5. Shearing
# plot_shape(axes[4], sheared, "Sheared", "purple")
# axes[4].set_title("Shearing")

# # # 6. Reflection
# plot_shape(axes[5], reflected, "Reflected (X-axis)", "orange")
# axes[5].set_title("Reflection (X-axis)")

# plt.tight_layout()
# plt.show()




import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# Utility Functions
# ----------------------------

def plot_shape(ax, points, label, color):
    """Plot a closed polygon shape on a given axis."""
    x = points[:, 0]
    y = points[:, 1]
    ax.plot(x, y, color=color, marker='o', label=label)
    ax.fill(x, y, color=color, alpha=0.2)
    ax.set_aspect('equal')
    ax.grid(True)
    ax.legend()

def add_homogeneous(points):
    """Convert Nx2 points to Nx3 homogeneous coordinates."""
    ones = np.ones((points.shape[0], 1))
    return np.hstack([points, ones])

def apply_transform(points, matrix):
    """Apply transformation matrix to points."""
    homogeneous = add_homogeneous(points)
    transformed = homogeneous @ matrix.T
    return transformed[:, :2]

# ----------------------------
# Transformation Matrices
# ----------------------------

def translation(tx, ty):
    return np.array([
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ])

def scaling(sx, sy):
    return np.array([
        [sx, 0,  0],
        [0,  sy, 0],
        [0,  0,  1]
    ])

def rotation(angle_deg):
    rad = np.radians(angle_deg)
    return np.array([
        [np.cos(rad), -np.sin(rad), 0],
        [np.sin(rad),  np.cos(rad), 0],
        [0, 0, 1]
    ])

def shearing(shx, shy):
    return np.array([
        [1, shx, 0],
        [shy, 1, 0],
        [0, 0, 1]
    ])

def reflection(axis):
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
        raise ValueError("Reflection axis must be 'x', 'y', or 'origin'.")

# ----------------------------
# Input Helpers with Validation
# ----------------------------

class InputError(Exception):
    """Custom exception for invalid user inputs."""
    pass

def get_float(prompt):
    """Get a float from user input."""
    value = input(prompt).strip()
    try:
        return float(value)
    except ValueError:
        raise InputError(f"Invalid number: '{value}'")

def get_positive_float(prompt, allow_zero=True):
    """Get a positive float (optionally allowing zero)."""
    val = get_float(prompt)
    if allow_zero:
        if val < 0:
            raise InputError("Value must be non-negative.")
    else:
        if val <= 0:
            raise InputError("Value must be strictly positive.")
    return val

def get_choice(prompt, choices):
    """Get a valid choice from a set of strings."""
    val = input(prompt).strip().lower()
    if val not in choices:
        raise InputError(f"Invalid choice '{val}'. Allowed: {', '.join(choices)}")
    return val

def should_close_shape(points):
    """Ensure last point equals first to close polygon."""
    if not np.array_equal(points[0], points[-1]):
        points = np.vstack([points, points[0]])
    return points

# ----------------------------
# Main Program with User Input
# ----------------------------

def main():
    # Example object (Triangle)
    object_points = np.array([
        [2, 1],
        [5, 1],
        [3.5, 4]
    ])
    object_points = should_close_shape(object_points)

    print("\nAvailable transformations: translation, scaling, rotation, shearing, reflection")
    print("You can apply multiple transformations sequentially.")
    print("Type 'done' when you are finished.\n")

    transformations = []
    try:
        while True:
            choice = input("Choose a transformation (or 'done'): ").strip().lower()
            if choice == 'done':
                break

            if choice == 'translation':
                tx = get_float("Enter tx (any real number): ")
                ty = get_float("Enter ty (any real number): ")
                transformations.append(('Translation', translation(tx, ty), {'color': 'red'}))

            elif choice == 'scaling':
                print("Scaling must be non-negative. Zero will collapse that axis.")
                sx = get_positive_float("Enter sx (>= 0): ", allow_zero=True)
                sy = get_positive_float("Enter sy (>= 0): ", allow_zero=True)
                if sx == 0 and sy == 0:
                    raise InputError("sx and sy cannot both be zero; that would collapse the object entirely.")
                transformations.append(('Scaling', scaling(sx, sy), {'color': 'green'}))

            elif choice == 'rotation':
                angle = get_float("Enter angle in degrees (any real number): ")
                transformations.append(('Rotation', rotation(angle), {'color': 'blue'}))

            elif choice == 'shearing':
                shx = get_float("Enter shx (any real number): ")
                shy = get_float("Enter shy (any real number): ")
                transformations.append(('Shearing', shearing(shx, shy), {'color': 'purple'}))

            elif choice == 'reflection':
                axis = get_choice("Enter axis ('x', 'y', 'origin'): ", {'x', 'y', 'origin'})
                transformations.append((f"Reflection ({axis})", reflection(axis), {'color': 'orange'}))

            else:
                print("Unknown transformation. Allowed: translation, scaling, rotation, shearing, reflection.")

        # Apply transformations sequentially
        results = []
        current = object_points.copy()
        results.append(("Original Object", current, {'color': 'black'}))

        for label, mat, style in transformations:
            current = apply_transform(current, mat)
            current = should_close_shape(current)
            results.append((label, current, style))

        # Plot results
        rows = int(np.ceil(len(results) / 2))
        fig, axes = plt.subplots(rows, 2, figsize=(12, 6 + 3 * (rows - 1)))
        axes = np.array(axes).flatten() if isinstance(axes, np.ndarray) else [axes]

        for i, (label, pts, style) in enumerate(results):
            plot_shape(axes[i], pts, label, style['color'])
            axes[i].set_title(label)

        # Hide any unused subplots
        for j in range(len(results), len(axes)):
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
