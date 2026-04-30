
import matplotlib.pyplot as plt

def bresenham_line(x1, y1, x2, y2):
    """Draw line using Bresenham's algorithm and return list of (x, y) points."""
    points = []

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy

    while True:
        points.append((x1, y1))
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy

    return points


def main():
    try:
        # User input
        x1 = int(input("Enter the x-coordinate of the first point: "))
        y1 = int(input("Enter the y-coordinate of the first point: "))
        x2 = int(input("Enter the x-coordinate of the second point: "))
        y2 = int(input("Enter the y-coordinate of the second point: "))

        # Compute line points
        line_points = bresenham_line(x1, y1, x2, y2)
        x_vals, y_vals = zip(*line_points)

        # Plotting the line
        plt.figure(figsize=(6, 6))
        plt.plot(x_vals, y_vals, color='blue', marker='o', markersize=4)
        plt.title("Bresenham's Line Drawing Algorithm")
        plt.xlabel("X-axis")
        plt.ylabel("Y-axis")
        plt.grid(True)
        plt.axis('equal')
        plt.show()

    except ValueError:
        print("Error: Please enter valid integer coordinates.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
