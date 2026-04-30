import matplotlib.pyplot as plt

def midpoint_circle(radius, xc=0, yc=0):
    if radius <= 0:
        print("Error: Radius must be positive.")
        return

    x, y = 0, radius
    p = 1 - radius
    points = []

    print(f"\n--- Midpoint Circle Algorithm Output ---")
    print(f"Center Coefficient (xc, yc): ({xc}, {yc})")
    print(f"Radius: {radius}")
    print("\n  x\t  y\t  p-value\tDecision")

    while x <= y:
        decision = "E" if p < 0 else "SE"
        print(f"{x:3d}\t{y:3d}\t{p:8.2f}\t{decision}")

        points.extend([
            ( x + xc,  y + yc), ( y + xc,  x + yc),
            (-x + xc,  y + yc), (-y + xc,  x + yc),
            (-x + xc, -y + yc), (-y + xc, -x + yc),
            ( x + xc, -y + yc), ( y + xc, -x + yc)
        ])

        if p < 0:
            p = p + 2 * x + 3
        else:
            p = p + 2 * (x - y) + 5
            y -= 1
        x += 1

    for pt in points:
        plt.plot(pt[0], pt[1], 'ro', markersize=2)

    plt.plot(xc, yc, 'bo', markersize=5, label=f"Center ({xc},{yc})")
    plt.title(f"Midpoint Circle (r={radius}, center=({xc},{yc}))")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.axis("equal")
    plt.grid(True)
    plt.legend()
    plt.show()


# ---- Main Execution ----
try:
    r = int(input("Enter radius: "))
    xc = int(input("Enter X-coordinate of center: "))
    yc = int(input("Enter Y-coordinate of center: "))
    midpoint_circle(r, xc, yc)
except ValueError:
    print("Invalid input. Please enter integers only.")
except Exception as e:
    print(f"Unexpected error: {e}")
