# Exercise L7.E2 - EcoMotion Autos acceleration analysis and plotting
from pathlib import Path


def get_speed(filename):
    """Read speed values (km/h) from the second column of a test-drive file."""
    speeds = []
    with open(filename, "r", encoding="utf-8") as infile:
        for line in infile:
            parts = line.strip().split()
            if len(parts) >= 2:
                speeds.append(int(parts[1]))
    return speeds


def convert_kmph_to_ms(filename):
    """Convert speeds read from filename from km/h to m/s (rounded to 4 decimals)."""
    speeds_kmph = get_speed(filename)
    return [round(v * 5 / 18, 4) for v in speeds_kmph]


def get_acceleration(filename):
    """Compute acceleration (m/s^2) over 100 ms intervals (rounded to 2 decimals)."""
    speeds_ms = convert_kmph_to_ms(filename)
    if not speeds_ms:
        return []
    accelerations = [0.0]
    dt = 0.1  # 100 milliseconds in seconds
    for i in range(1, len(speeds_ms)):
        acc = round((speeds_ms[i] - speeds_ms[i - 1]) / dt, 2)
        accelerations.append(acc)
    return accelerations


def write_svg_plot(times_s, series_dict, svg_path):
    """Write a clean standalone SVG line chart from the computed acceleration data."""
    width, height = 720, 440
    left, right, top, bottom = 75, 30, 45, 60
    plot_w = width - left - right
    plot_h = height - top - bottom

    all_y = [v for vals in series_dict.values() for v in vals]
    max_y = max(all_y) * 1.1 if all_y else 1.0
    max_x = max(times_s) if times_s else 1.0

    def sx(x):
        return left + (x / max_x) * plot_w

    def sy(y):
        return top + plot_h - (y / max_y) * plot_h

    colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{left + plot_w / 2:.1f}" y="26" text-anchor="middle" font-family="sans-serif" font-size="15" font-weight="bold">Acceleration vs Time</text>',
        f'<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" fill="none" stroke="#333333" stroke-width="1"/>',
    ]

    # Grid lines and ticks
    for tick in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
        tx = sx(tick)
        lines.append(f'<line x1="{tx:.1f}" y1="{top}" x2="{tx:.1f}" y2="{top + plot_h}" stroke="#e5e5e5" stroke-width="1"/>')
        lines.append(f'<text x="{tx:.1f}" y="{top + plot_h + 18}" text-anchor="middle" font-family="sans-serif" font-size="11">{tick:.1f}</text>')

    y_step = 10
    y_val = 0
    while y_val <= max_y:
        ty = sy(y_val)
        lines.append(f'<line x1="{left}" y1="{ty:.1f}" x2="{left + plot_w}" y2="{ty:.1f}" stroke="#e5e5e5" stroke-width="1"/>')
        lines.append(f'<text x="{left - 10}" y="{ty + 4:.1f}" text-anchor="end" font-family="sans-serif" font-size="11">{y_val}</text>')
        y_val += y_step

    # Curves and legend
    for idx, (label, accs) in enumerate(series_dict.items()):
        color = colors[idx % len(colors)]
        pts = " ".join(f"{sx(t):.1f},{sy(a):.1f}" for t, a in zip(times_s, accs))
        lines.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.2" points="{pts}"/>')
        ly = top + 18 + idx * 20
        lines.append(f'<line x1="{left + 14}" y1="{ly}" x2="{left + 36}" y2="{ly}" stroke="{color}" stroke-width="2.5"/>')
        lines.append(f'<text x="{left + 44}" y="{ly + 4}" font-family="sans-serif" font-size="12">{label}</text>')

    lines.append(f'<text x="{left + plot_w / 2:.1f}" y="{height - 14}" text-anchor="middle" font-family="sans-serif" font-size="12">Time (s)</text>')
    lines.append(
        f'<text x="20" y="{top + plot_h / 2:.1f}" text-anchor="middle" font-family="sans-serif" font-size="12" '
        f'transform="rotate(-90 20 {top + plot_h / 2:.1f})">Acceleration (m/s^2)</text>'
    )
    lines.append("</svg>")
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def plot_accelerations(times_s, series_dict, plots_dir):
    """Plot with matplotlib if installed, and always generate an SVG chart."""
    write_svg_plot(times_s, series_dict, plots_dir / "acceleration_vs_time.svg")
    try:
        import matplotlib.pyplot as plt

        plt.figure(figsize=(8, 5))
        for label, accs in series_dict.items():
            plt.plot(times_s, accs, marker="o", label=label)
        plt.title("Acceleration Vs Time")
        plt.xlabel("Time (s)")
        plt.ylabel("Acceleration (ms^-2)")
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.legend()
        plt.tight_layout()
        plt.savefig(plots_dir / "acceleration_vs_time.png", dpi=150)
        plt.close()
    except ImportError:
        pass


def main():
    repo_root = Path(__file__).resolve().parent.parent
    data_dir = repo_root / "data"
    plots_dir = repo_root / "plots"

    times_s = [t / 1000.0 for t in range(0, 1001, 100)]
    models = ["model1", "model2", "model3"]
    accelerations = {}

    for name in models:
        accelerations[name] = get_acceleration(data_dir / f"{name}.txt")

    max_file = data_dir / "max_acceleration.txt"
    with open(max_file, "w", encoding="utf-8") as outfile:
        for name in models:
            max_acc = max(accelerations[name])
            outfile.write(f"{name} {max_acc:.2f}\n")

    plot_accelerations(times_s, accelerations, plots_dir)
    for name in models:
        print(f"{name}: max acceleration = {max(accelerations[name]):.2f} m/s^2")


if __name__ == "__main__":
    main()
