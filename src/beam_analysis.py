# Exercise L7.E1 - Beam maximum deflection and maximum bending stress calculator
import sys
from pathlib import Path


def calculate_beam_metrics(length_m, youngs_gpa, inertia_m4, load_kn):
    """Compute center deflection (m) and bending stress (Pa) in SI units."""
    load_n = load_kn * 1e3
    youngs_pa = youngs_gpa * 1e9
    max_deflection = (load_n * (length_m ** 3)) / (48.0 * youngs_pa * inertia_m4)
    max_stress = (load_n * length_m) / (4.0 * inertia_m4)
    return max_deflection, max_stress


def analyze_beams(filepath):
    results = []
    with open(filepath, "r", encoding="utf-8") as infile:
        for idx, line in enumerate(infile, start=1):
            line = line.strip()
            if not line:
                continue
            length_m, youngs_gpa, inertia_m4, load_kn = map(float, line.split())
            d_max, s_max = calculate_beam_metrics(length_m, youngs_gpa, inertia_m4, load_kn)
            results.append(
                f"Beam {idx}: Length: {length_m:.1f} m, "
                f"Max Deflection: {d_max:.6f} m, "
                f"Max Bending Stress: {s_max:.2f} Pa"
            )
    return results


def main():
    default_file = Path(__file__).resolve().parent.parent / "data" / "beam_data.txt"
    filepath = Path(sys.argv[1]) if len(sys.argv) >= 2 else default_file
    for line in analyze_beams(filepath):
        print(line)


if __name__ == "__main__":
    main()
