# import matplotlib.pyplot as plt

# def plot_circle_points(xc, yc, x, y):
#     # Plot 8 symmetric points
#     plt.plot(xc + x, yc + y, 'ro')
#     plt.plot(xc - x, yc + y, 'ro')
#     plt.plot(xc + x, yc - y, 'ro')
#     plt.plot(xc - x, yc - y, 'ro')
#     plt.plot(xc + y, yc + x, 'ro')
#     plt.plot(xc - y, yc + x, 'ro')
#     plt.plot(xc + y, yc - x, 'ro')
#     plt.plot(xc - y, yc - x, 'ro')

# def bresenham_circle(xc, yc, r):
#     x = 0
#     y = r
#     p = 3 - 2 * r  # initial decision parameter

#     while x <= y:
#         plot_circle_points(xc, yc, x, y)
#         if p < 0:
#             p = p + 4 * x + 6
#         else:
#             p = p + 4 * (x - y) + 10
#             y -= 1
#         x += 1

# # Example: center (0, 0) and radius 10
# plt.figure(figsize=(6,6))
# bresenham_circle(0, 0, 30)
# plt.axis('equal')
# plt.grid(True)
# plt.title("Bresenham's Circle Drawing Algorithm")
# plt.show()



import matplotlib.pyplot as plt

def plot_circle_points(xc, yc, x, y):
    """Plot 8 symmetric points of the circle."""
    try:
        plt.plot(xc + x, yc + y, 'ro')
        plt.plot(xc - x, yc + y, 'ro')
        plt.plot(xc + x, yc - y, 'ro')
        plt.plot(xc - x, yc - y, 'ro')
        plt.plot(xc + y, yc + x, 'ro')
        plt.plot(xc - y, yc + x, 'ro')
        plt.plot(xc + y, yc - x, 'ro')
        plt.plot(xc - y, yc - x, 'ro')
    except Exception as e:
        print(f"Error plotting points: {e}")

def bresenham_circle(xc, yc, r):
    """Draw a circle using Bresenham's algorithm with error handling."""
    try:
        # Validate inputs
        if not all(isinstance(i, (int, float)) for i in [xc, yc, r]):
            raise TypeError("Center coordinates and radius must be numbers.")
        if r < 0:
            raise ValueError("Radius cannot be negative.")

        x = 0
        y = int(r)
        p = 3 - 2 * r  # initial decision parameter

        while x <= y:
            plot_circle_points(xc, yc, x, y)
            if p < 0:
                p = p + 4 * x + 6
            else:
                p = p + 4 * (x - y) + 10
                y -= 1
            x += 1

    except (TypeError, ValueError) as e:
        print(f"Input Error: {e}")
    except Exception as e:
        print(f"Unexpected Error: {e}")

# Example: Draw circle safely
try:
    plt.figure(figsize=(6, 6))
    bresenham_circle(0, 0, 30)
    plt.axis('equal')
    plt.grid(True)
    plt.title("Bresenham's Circle Drawing Algorithm with Exception Handling")
    plt.show()
except Exception as e:
    print(f"Plotting failed: {e}")
