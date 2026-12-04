#!/usr/bin/env python3
"""WCAG contrast ratio between two hex colors.

Usage: python contrast_checker.py "#ffffff" "#1e1e1e"
"""
import sys


def luminance(hex_color):
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    r = ratio(sys.argv[1], sys.argv[2])
    print(f"Contrast ratio: {r:.2f}:1")
    print("AA normal text (4.5):", "pass" if r >= 4.5 else "fail")
    print("AA large text (3.0):", "pass" if r >= 3 else "fail")
    print("AAA normal text (7.0):", "pass" if r >= 7 else "fail")
