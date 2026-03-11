#!/usr/bin/env python3
"""ASCII donut renderer (torus) — zero dependencies. Based on donut.c math."""
import math, sys

def render_donut(A=0, B=0, width=40, height=22):
    output = [' '] * (width * height)
    zbuf = [0.0] * (width * height)
    chars = ".,-~:;=!*#$@"
    cos_A, sin_A = math.cos(A), math.sin(A)
    cos_B, sin_B = math.cos(B), math.sin(B)
    theta = 0
    while theta < 2 * math.pi:
        cos_t, sin_t = math.cos(theta), math.sin(theta)
        phi = 0
        while phi < 2 * math.pi:
            cos_p, sin_p = math.cos(phi), math.sin(phi)
            cx = cos_t + 2  # circle x
            x = cx * (cos_B * cos_p + sin_A * sin_B * sin_p) - sin_t * cos_A * sin_B
            y = cx * (sin_B * cos_p - sin_A * cos_B * sin_p) + sin_t * cos_A * cos_B  # fixed typo
            z = 1 / (sin_p * cx * cos_A + sin_t * sin_A + 5)
            xp = int(width/2 + width/2.5 * z * x)
            yp = int(height/2 - height/2.5 * z * y)
            L = cos_p * cos_t * sin_B - cos_A * cos_t * sin_p - sin_A * sin_t + cos_B * (cos_A * sin_t - cos_t * sin_A * sin_p)
            if 0 <= xp < width and 0 <= yp < height and z > zbuf[yp * width + xp]:
                zbuf[yp * width + xp] = z
                idx = max(0, int(L * 8))
                output[yp * width + xp] = chars[min(idx, len(chars)-1)]
            phi += 0.07
        theta += 0.02
    lines = []
    for j in range(height):
        lines.append(''.join(output[j*width:(j+1)*width]))
    return '\n'.join(lines)

def test():
    frame = render_donut(0.5, 0.5)
    assert len(frame) > 0
    non_space = sum(1 for c in frame if c not in ' \n')
    assert non_space > 50, f"Donut should have substance, got {non_space} non-space chars"
    print(frame)
    print(f"\nRendered donut with {non_space} lit pixels. Tests passed!")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "animate":
        import time
        A, B = 0, 0
        while True:
            print("\x1b[H" + render_donut(A, B))
            A += 0.04; B += 0.02; time.sleep(0.03)
    else:
        test()
