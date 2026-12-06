"""Repeat-extract coloured experimental markers from archived Keshavarzzadeh (2020) Fig. 3.

This is a same-raster image-processing repeat, not a fresh PDF render or an
independent human extraction. It writes provisional plotted-axis coordinates
only; it must not be used for fitting, scoring, calibration, or validation.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

import cv2
import pandas as pd


SERIES = {
    "0.0": ((100, 100, 100), (112, 255, 255)),
    "0.55": ((115, 35, 70), (140, 255, 255)),
    "1.15": ((145, 100, 100), (155, 255, 255)),
    "1.67": ((0, 100, 70), (8, 255, 255)),
}
PANELS = {
    "3a": {"y_pixels": (10, 588), "x_right": 665},
    "3b": {"y_pixels": (824, 1388), "x_right": 658},
}


def extract(image_path: Path) -> pd.DataFrame:
    image = cv2.imread(str(image_path))
    if image is None:
        raise ValueError(f"Could not read image: {image_path}")
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    rows = []
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))

    for panel, calibration in PANELS.items():
        y0, y1 = calibration["y_pixels"]
        x_right = calibration["x_right"]
        for salinity, (lower, upper) in SERIES.items():
            mask = cv2.inRange(hsv, lower, upper)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
            _, _, stats, centroids = cv2.connectedComponentsWithStats(mask)
            points = []
            for index, (x, y, width, height, area) in enumerate(stats[1:], 1):
                cx, cy = centroids[index]
                if not (
                    y0 + 15 <= cy <= y1 - 15
                    and area >= 20
                    and width < 35
                    and height < 35
                ):
                    continue
                # Remove the legend glyphs without excluding plotted markers.
                if panel == "3a" and cx < 190 and cy < 200:
                    continue
                if panel == "3b" and cx < 200 and cy < 1000:
                    continue
                points.append(
                    (float(cx), float(cy), int(area), int(width), int(height))
                )

            points.sort(key=lambda point: point[0])
            if len(points) != 5:
                raise RuntimeError(
                    f"{panel}/{salinity}: expected 5 markers, found {len(points)}"
                )

            for order, (cx, cy, area, width, height) in enumerate(points, 1):
                temperature = 290 + (cx - 89) * 40 / (x_right - 89)
                flux = 3.5 - (cy - y0) * 3 / (y1 - y0)
                overlap = (
                    panel == "3a"
                    and salinity in {"0.55", "1.15"}
                    and order == 1
                )
                rows.append(
                    {
                        "panel": panel,
                        "salinity_mol_l": float(salinity),
                        "point_order": order,
                        "pixel_x": round(cx, 3),
                        "pixel_y": round(cy, 3),
                        "plotted_temperature_K": round(temperature, 5),
                        "plotted_flux_1e3_kg_m2_s": round(flux, 5),
                        "component_area_px": area,
                        "component_width_px": width,
                        "component_height_px": height,
                        "marker_overlap_flag": overlap,
                    }
                )
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    frame = extract(args.image)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(args.output, index=False)
    digest = hashlib.sha256(args.output.read_bytes()).hexdigest()
    print(f"Wrote {len(frame)} provisional points; SHA-256={digest}")


if __name__ == "__main__":
    main()
