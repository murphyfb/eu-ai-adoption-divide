"""Create reproducible CVD audit plates using Machado 2009 and Brettel 1997."""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.charts import GAP_NEGATIVE, GAP_POSITIVE, SIZE_COLORS
from src.data_loader import load_dashboard_data

OUT = ROOT / "audit_artifacts"
OUT.mkdir(exist_ok=True)

# Machado, Oliveira & Fernandes (2009), severity 1.0. Matrices are applied in
# linear-light sRGB; see https://doi.org/10.1109/TVCG.2009.113. True tritanopia
# uses Brettel et al. (1997), since Machado's tritan case approximates severe
# tritanomaly rather than complete S-cone loss.
MACHADO_MATRICES = {
    "protanopia": np.array([[0.152286, 1.052583, -0.204868],
                            [0.114503, 0.786281, 0.099216],
                            [-0.003882, -0.048116, 1.051998]]),
    "deuteranopia": np.array([[0.367322, 0.860646, -0.227968],
                              [0.280085, 0.672501, 0.047413],
                              [-0.011820, 0.042940, 0.968881]]),
}


def parse_hex(color: str) -> np.ndarray:
    return np.array([int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)], dtype=float)


def linearize(rgb: np.ndarray) -> np.ndarray:
    return np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)


def gamma_encode(rgb: np.ndarray) -> np.ndarray:
    return np.where(rgb <= 0.0031308, 12.92 * rgb, 1.055 * np.maximum(rgb, 0) ** (1 / 2.4) - 0.055)


def simulate_machado(rgb: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    return np.clip(gamma_encode(linearize(rgb) @ matrix.T), 0, 1)


def simulate_brettel_tritan(rgb: np.ndarray) -> np.ndarray:
    from daltonlens import simulate as dl_simulate

    simulator = dl_simulate.Simulator_Brettel1997()
    sample = np.rint(np.clip(rgb, 0, 1).reshape(1, 1, 3) * 255).astype(np.uint8)
    output = simulator.simulate_cvd(sample, dl_simulate.Deficiency.TRITAN, severity=1.0)
    return output.reshape(3).astype(float) / 255


def rgb_to_lab(rgb: np.ndarray) -> np.ndarray:
    xyz = linearize(rgb) @ np.array([[0.4124564, 0.2126729, 0.0193339],
                                      [0.3575761, 0.7151522, 0.1191920],
                                      [0.1804375, 0.0721750, 0.9503041]])
    xyz = xyz / np.array([0.95047, 1.0, 1.08883])
    delta = 6 / 29
    f = np.where(xyz > delta ** 3, np.cbrt(xyz), xyz / (3 * delta ** 2) + 4 / 29)
    return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])


def hex_color(rgb: np.ndarray) -> str:
    return "#" + "".join(f"{round(float(c) * 255):02X}" for c in rgb)


def font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for name in ("arial.ttf", "segoeui.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main() -> None:
    base = {**SIZE_COLORS, "Gap positive": GAP_POSITIVE, "Gap negative": GAP_NEGATIVE}
    originals = {name: parse_hex(color) for name, color in base.items()}
    transforms = {
        "protanopia": lambda rgb: simulate_machado(rgb, MACHADO_MATRICES["protanopia"]),
        "deuteranopia": lambda rgb: simulate_machado(rgb, MACHADO_MATRICES["deuteranopia"]),
        "tritanopia": simulate_brettel_tritan,
    }
    matrix_colors = {
        vision: {name: transform(rgb) for name, rgb in originals.items()}
        for vision, transform in transforms.items()
    }

    results = {"models": {"protanopia": "Machado, Oliveira & Fernandes (2009)",
                           "deuteranopia": "Machado, Oliveira & Fernandes (2009)",
                           "tritanopia": "Brettel, Viénot & Mollon (1997), DaltonLens-Python 0.1.5"},
               "severity": 1.0,
               "references": ["https://doi.org/10.1109/TVCG.2009.113", "https://doi.org/10.1364/JOSAA.14.002647"],
               "note": "Full-severity protanopia/deuteranopia use Machado severity-1 transforms; true tritanopia uses the Brettel 1997 dichromacy model.",
               "source_palette": base, "simulated_hex": {}, "size_palette_pairwise_delta_e76": {}}
    size_names = list(SIZE_COLORS)
    for vision, colors in matrix_colors.items():
        results["simulated_hex"][vision] = {name: hex_color(rgb) for name, rgb in colors.items()}
        pairs = {}
        for i, name_a in enumerate(size_names):
            for name_b in size_names[i + 1:]:
                lab_a, lab_b = rgb_to_lab(colors[name_a]), rgb_to_lab(colors[name_b])
                pairs[f"{name_a} vs {name_b}"] = round(float(np.linalg.norm(lab_a - lab_b)), 2)
        results["size_palette_pairwise_delta_e76"][vision] = pairs

    (OUT / "cvd_simulation_results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")

    # Diagnostic plate: actual project data mapped with actual project colors,
    # then transformed to each simulated view. It shows labels alongside color.
    data = load_dashboard_data()
    trend = data["trend"].sort_values("year")
    compare = data["adoption"].query("year == '2025' and geo in ['DE', 'DK', 'FR', 'RO', 'SI']")
    gaps = data["gap"].query("year == '2025'").sort_values("large_minus_small_pp", ascending=False).head(9)
    heat = data["adoption"].query("size_emp == '10-49' and geo in ['AT','BE','BG','CY','CZ','DE','DK','EE']")
    heat_countries = ["Austria", "Belgium", "Bulgaria", "Cyprus", "Czechia", "Germany", "Denmark", "Estonia"]
    heat = heat.assign(country_name=pd.Categorical(heat.country_name, categories=heat_countries, ordered=True)).sort_values(["country_name", "year"])
    heat_matrix = heat.pivot(index="country_name", columns="year", values="value")

    width, height = 1840, 2500
    panel_w, panel_h = width // 2, height // 2
    all_views = [("Normal sRGB", None), ("Protanopia · Machado 2009", transforms["protanopia"]),
                 ("Deuteranopia · Machado 2009", transforms["deuteranopia"]),
                 ("Tritanopia · Brettel 1997", transforms["tritanopia"])]
    image = Image.new("RGB", (width, height), "#F2F5F7")
    d = ImageDraw.Draw(image)
    title_f, section_f, body_f, small_f = font(32), font(22), font(16), font(13)

    for i, (view_name, transform) in enumerate(all_views):
        x0, y0 = (i % 2) * panel_w, (i // 2) * panel_h
        d.rounded_rectangle((x0 + 14, y0 + 14, x0 + panel_w - 14, y0 + panel_h - 14), radius=16, fill="white", outline="#CCD6DE", width=2)
        d.text((x0 + 34, y0 + 28), view_name, fill="#183044", font=title_f)

        def getc(code: str) -> tuple[int, int, int]:
            rgb = originals[code] if transform is None else transform(originals[code])
            return tuple(int(v) for v in np.rint(rgb * 255))

        # Palette keys/codes are the exact values consumed by src/charts.py.
        d.text((x0 + 34, y0 + 80), "Dashboard palette · size labels remain visible", fill="#183044", font=section_f)
        for j, (code, name) in enumerate(zip(size_names, ["Small", "Medium", "Large"])):
            sx = x0 + 34 + j * 260
            d.rounded_rectangle((sx, y0 + 116, sx + 58, y0 + 158), radius=5, fill=getc(code))
            d.text((sx + 70, y0 + 120), f"{name} ({base[code]})", fill="#183044", font=body_f)

        # Actual aggregate trend rendered as three labeled series.
        d.text((x0 + 34, y0 + 180), "Actual EU27 trend (percent)", fill="#183044", font=section_f)
        gx, gy, gw, gh = x0 + 56, y0 + 220, 680, 165
        d.line((gx, gy + gh, gx + gw, gy + gh), fill="#566875", width=2)
        d.line((gx, gy, gx, gy + gh), fill="#566875", width=2)
        years = trend.year.astype(str).tolist()
        for j, year in enumerate(years):
            xx = gx + int(j * gw / max(1, len(years) - 1))
            d.text((xx - 18, gy + gh + 6), year, fill="#344955", font=small_f)
        y_values = []
        for code in size_names:
            values = trend[code].astype(float).tolist()
            pts = [(gx + int(j * gw / max(1, len(values) - 1)), gy + gh - int(v / 65 * gh)) for j, v in enumerate(values)]
            dash = {"10-49": 1, "50-249": 2, "GE250": 3}[code]
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                steps = int(np.hypot(x2 - x1, y2 - y1))
                for start in range(0, steps, 14):
                    if dash == 1 and (start // 14) % 2:
                        continue
                    if dash == 3 and (start // 14) % 3:
                        continue
                    end = min(start + (14 if dash != 3 else 4), steps)
                    a, b = start / steps, end / steps
                    d.line((int(x1 + (x2-x1)*a), int(y1 + (y2-y1)*a), int(x1 + (x2-x1)*b), int(y1 + (y2-y1)*b)), fill=getc(code), width=5)
            for xx, yy in pts:
                if code == "10-49":
                    d.ellipse((xx - 5, yy - 5, xx + 5, yy + 5), fill=getc(code), outline="white", width=1)
                elif code == "50-249":
                    d.rectangle((xx - 5, yy - 5, xx + 5, yy + 5), fill=getc(code), outline="white", width=1)
                else:
                    d.polygon([(xx, yy - 7), (xx + 7, yy), (xx, yy + 7), (xx - 7, yy)], fill=getc(code), outline="white")
            y_values.append((code, values[-1]))
        for j, (code, val) in enumerate(y_values):
            d.text((gx + 14 + (j % 2) * 190, gy + 10 + (j // 2) * 23), f"{SIZE_LABELS.get(code, code)} {val:.1f}%", fill=getc(code), font=small_f)

        # Actual 2025 grouped comparison, five app-default countries.
        d.text((x0 + 34, y0 + 438), "Actual 2025 comparison · five selected countries", fill="#183044", font=section_f)
        selected = ["Germany", "Denmark", "France", "Romania", "Slovenia"]
        bar_x, bar_y = x0 + 166, y0 + 484
        for ri, country in enumerate(selected):
            yy = bar_y + ri * 25
            d.text((x0 + 38, yy + 1), country, fill="#344955", font=small_f)
            for si, code in enumerate(size_names):
                row = compare.loc[(compare.country_name == country) & (compare.size_emp == code)]
                if row.empty:
                    continue
                value = float(row.value.iloc[0]); bx = bar_x + int(si * 202)
                bw = max(2, int(value * 1.38))
                d.rectangle((bx, yy, bx + bw, yy + 12), fill=getc(code), outline="#183044", width=1)
                pattern = {"10-49": "", "50-249": "/", "GE250": "x"}[code]
                if pattern:
                    for offset in range(-12, bw + 12, 10):
                        xa, xb = max(bx, bx + offset), min(bx + bw, bx + offset + 12)
                        if xa <= xb:
                            ya, yb = yy + 12 - (xa - (bx + offset)), yy + 12 - (xb - (bx + offset))
                            d.line((xa, ya, xb, yb), fill="#183044", width=1)
                d.text((bx + max(4, int(value * 1.38)) + 3, yy - 1), f"{value:.1f}%", fill="#183044", font=small_f)
        for si, code in enumerate(size_names):
            d.rectangle((bar_x + si * 202, y0 + 620, bar_x + si * 202 + 18, y0 + 634), fill=getc(code))
            d.text((bar_x + si * 202 + 24, y0 + 618), SIZE_LABELS.get(code, code), fill="#183044", font=small_f)

        # Actual top nine gap values; encoding uses sign rather than size color.
        d.text((x0 + 34, y0 + 658), "Actual 2025 gap · Large − Small (pp), zero baseline", fill="#183044", font=section_f)
        zero_x, top_y = x0 + 95, y0 + 700
        d.line((zero_x, top_y - 4, zero_x, top_y + 9 * 17), fill="#283845", width=2)
        for ri, row in enumerate(gaps.itertuples(index=False)):
            yy = top_y + ri * 17
            value = float(row.large_minus_small_pp)
            d.text((x0 + 36, yy), row.country_name[:14], fill="#344955", font=small_f)
            color_key = "Gap positive" if value >= 0 else "Gap negative"
            d.rectangle((zero_x, yy, zero_x + int(value * 5), yy + 11), fill=getc(color_key))
            d.text((zero_x + int(value * 5) + 4, yy - 2), f"{value:+.1f} pp", fill="#183044", font=small_f)

        # Actual small-enterprise heatmap values on a fixed 0–80 scale.
        d.text((x0 + 34, y0 + 878), "Actual Small-enterprise heatmap · fixed 0–80% scale", fill="#183044", font=section_f)
        palette = ["#FFFFFF", "#F7FBFF", "#E6F0F8", "#D6E7F3", "#C6DBEF"]
        gradient = [parse_hex(color) for color in palette]
        for ri, (country, row) in enumerate(heat_matrix.iterrows()):
            yy = y0 + 918 + ri * 22
            d.text((x0 + 38, yy + 3), str(country), fill="#344955", font=small_f)
            for ci, year in enumerate(years):
                val = float(row[year]); ratio = val / 80 * (len(gradient) - 1); lo = min(int(ratio), len(gradient) - 2); frac = ratio - lo
                cell = gradient[lo] * (1 - frac) + gradient[lo + 1] * frac
                d.rectangle((x0 + 190 + ci * 115, yy, x0 + 300 + ci * 115, yy + 20), fill=tuple(int(v * 255) for v in cell), outline="#9DB2C0")
                d.text((x0 + 213 + ci * 115, yy + 3), f"{val:.1f}%", fill="#112233", font=small_f)
        for ci, year in enumerate(years):
            d.text((x0 + 224 + ci * 115, y0 + 1094), year, fill="#344955", font=small_f)

    path = OUT / "cvd_dashboard_diagnostic.png"
    image.save(path, optimize=True)
    print(json.dumps({"image": str(path), "results": results}, indent=2))


if __name__ == "__main__":
    import pandas as pd
    from src.transformations import SIZE_LABELS

    main()
