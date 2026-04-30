#include<bits/stdc++.h>
using namespace std;

void DDALine(int x0,int y0,int x1,int y1){
  int dx = x1-x0;
  int dy = y1-y0;

  int step = abs(dx)>abs(dy)?abs(dx):abs(dy); 
  float x_incr = float(dx)/step;
  float y_incr = float(dy)/step;

  float x = x0;
  float y = y0;


  for(int i =0;i<step;i++){
    cout<<round(x)<<" "<<round(y)<<"\n";
    x+= x_incr;
    y+= y_incr;
  }
}


int main(){
    int x0= 200; 
    int y0=180;
    int x1= 180;
    int y1= 160;

    DDALine(x0,y0,x1,y1);

    return 0;
}

import numpy as np
import matplotlib.pyplot as plt

class InputError(Exception):
    pass


# Compute region code
def compute_code(x, y, xmin, ymin, xmax, ymax):
    code = 0
    TOP, BOTTOM, RIGHT, LEFT = 8, 4, 2, 1

    if y > ymax: code |= TOP
    if y < ymin: code |= BOTTOM
    if x > xmax: code |= RIGHT
    if x < xmin: code |= LEFT

    return code


def cohen_sutherland_clip(x1, y1, x2, y2, xmin, ymin, xmax, ymax):

    code1 = compute_code(x1, y1, xmin, ymin, xmax, ymax)
    code2 = compute_code(x2, y2, xmin, ymin, xmax, ymax)

    accepted = False

    while True:
        # Case 1: both inside
        if code1 == 0 and code2 == 0:
            accepted = True
            break

        # Case 2: both share an outside region
        elif (code1 & code2) != 0:
            break

        # Case 3: clipping needed
        else:
            # Choose point outside window
            if code1 != 0:
                code_out = code1
                x, y = x1, y1
            else:
                code_out = code2
                x, y = x2, y2

            # TOP
            if code_out & 8:
                x_new = x + (x2 - x1) * (ymax - y) / (y2 - y1)
                y_new = ymax

            # BOTTOM
            elif code_out & 4:
                x_new = x + (x2 - x1) * (ymin - y) / (y2 - y1)
                y_new = ymin

            # RIGHT
            elif code_out & 2:
                y_new = y + (y2 - y1) * (xmax - x) / (x2 - x1)
                x_new = xmax

            # LEFT
            elif code_out & 1:
                y_new = y + (y2 - y1) * (xmin - x) / (x2 - x1)
                x_new = xmin

            # Replace the clipped point
            if code_out == code1:
                x1, y1 = x_new, y_new
                code1 = compute_code(x1, y1, xmin, ymin, xmax, ymax)
            else:
                x2, y2 = x_new, y_new
                code2 = compute_code(x2, y2, xmin, ymin, xmax, ymax)

    return accepted, (x1, y1, x2, y2)


# =====================
# MAIN PROGRAM
# =====================
try:
    print("Enter clipping window:")
    xmin = float(input("xmin: "))
    ymin = float(input("ymin: "))
    xmax = float(input("xmax: "))
    ymax = float(input("ymax: "))

    if xmin >= xmax or ymin >= ymax:
        raise InputError("Invalid window: xmin<xmax and ymin<ymax required.")

    print("\nEnter line endpoints:")
    x1 = float(input("x1: "))
    y1 = float(input("y1: "))
    x2 = float(input("x2: "))
    y2 = float(input("y2: "))

    accepted, clipped = cohen_sutherland_clip(x1, y1, x2, y2, xmin, ymin, xmax, ymax)

    # Plot
    plt.figure(figsize=(6,6))

    # Draw clipping window
    plt.plot([xmin, xmax, xmax, xmin, xmin],
             [ymin, ymin, ymax, ymax, ymin],
             "k-", label="Clipping Window")

    # Draw original line
    plt.plot([x1, x2], [y1, y2], "r--", label="Original Line")

    # If accepted, draw clipped line
    if accepted:
        x1c, y1c, x2c, y2c = clipped
        plt.plot([x1c, x2c], [y1c, y2c], "g-", linewidth=2, label="Clipped Line")
        print("\nClipped line:", clipped)
    else:
        print("\nLine is completely outside window.")

    plt.axis("equal")
    plt.grid(True)
    plt.legend()
    plt.title("Cohen-Sutherland Line Clipping")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.show()

except InputError as e:
    print("Input Error:", e)

except Exception as e:
    print("Unexpected Error:", e)

