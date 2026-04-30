import matplotlib.pyplot as plt

def plot_ellipse_points(xc, yc, x, y):
    """Plot 4-way symmetric points for ellipse."""
    try:
        points = [
            (xc + x, yc + y), (xc - x, yc + y),
            (xc + x, yc - y), (xc - x, yc - y)
        ]
        return points
    except Exception as e:
        print(f"Error in plot_ellipse_points(): {e}")
        return []


def midpoint_ellipse(xc, yc, rx, ry):
    """Midpoint ellipse drawing algorithm."""
    try:
        if rx <= 0 or ry <= 0:
            raise ValueError("Both rx and ry must be positive numbers.")

        ellipse_points = []

        # Region 1
        x = 0
        y = ry
        rx2 = rx * rx
        ry2 = ry * ry
        p1 = ry2 - (rx2 * ry) + (0.25 * rx2)

        dx = 2 * ry2 * x
        dy = 2 * rx2 * y

        while dx < dy:
            ellipse_points += plot_ellipse_points(xc, yc, x, y)
            x += 1
            dx = 2 * ry2 * x
            if p1 < 0:
                p1 += ry2 * (2 * x + 1)
            else:
                y -= 1
                dy = 2 * rx2 * y
                p1 += ry2 * (2 * x + 1) - rx2 * (2 * y)
        
        # Region 2
        p2 = (ry2) * (x + 0.5) ** 2 + (rx2) * (y - 1) ** 2 - (rx2 * ry2)
        while y >= 0:
            ellipse_points += plot_ellipse_points(xc, yc, x, y)
            y -= 1
            dy = 2 * rx2 * y
            if p2 > 0:
                p2 -= rx2 * (2 * y - 1)
            else:
                x += 1
                dx = 2 * ry2 * x
                p2 += ry2 * (2 * x) - rx2 * (2 * y - 1)

        return ellipse_points

    except ValueError as ve:
        print(f"Value Error: {ve}")
        return []
    except TypeError:
        print("Type Error: Please ensure xc, yc, rx, and ry are numeric values.")
        return []
    except Exception as e:
        print(f"Unexpected Error in midpoint_ellipse(): {e}")
        return []


def visualize_ellipse(xc, yc, rx, ry):
    """Visualize the ellipse using matplotlib."""
    try:
        points = midpoint_ellipse(xc, yc, rx, ry)
        if not points:
            print("No points generated for the ellipse. Check inputs.")
            return

        x_vals, y_vals = zip(*points)

        plt.figure(figsize=(6,6))
        plt.scatter(x_vals, y_vals, color='blue', s=10)
        plt.scatter(xc, yc, c='r', label='Center', s=50)
        plt.text(xc + 10, yc, f'Center({int(xc)}, {int(yc)})', color='green', fontsize=12)

        plt.title("Midpoint Ellipse Drawing Algorithm")
        plt.legend(loc=1)
        plt.xlabel("X-axis")
        plt.ylabel("Y-axis")
        plt.axis('equal')
        plt.grid(True)
        plt.show()

    except Exception as e:
        print(f"Error in visualize_ellipse(): {e}")


# ---- Main Execution ----
try:
    xc = int(input("Enter X coordinate of center: "))
    yc = int(input("Enter Y coordinate of center: "))
    rx = int(input("Enter X radius (rx): "))
    ry = int(input("Enter Y radius (ry): "))

    visualize_ellipse(xc, yc, rx, ry)

except ValueError:
    print("Invalid input. Please enter numeric values only.")
except Exception as e:
    print(f"Unexpected error in main program: {e}")
