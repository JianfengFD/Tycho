"""Check a local Figure 2 run against the published daily series and summary."""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
# Reproduction tolerance in km; not an orbital uncertainty or a score.
ATOL = 0.001


def main():
    ref = HERE / "reference"
    try:
        def read_csv(folder):
            return np.genfromtxt(folder / "solar_accuracy.csv", delimiter=",", names=True)

        actual, expected = read_csv(HERE), read_csv(ref)
        summary = json.loads((HERE / "solar_accuracy.json").read_text())
        target = json.loads((ref / "solar_accuracy.json").read_text())
    except FileNotFoundError as exc:
        raise SystemExit(f"{exc}. Run solar_accuracy.py first.") from exc
    for data in (actual, expected):
        np.testing.assert_array_equal(data["day_tdb"], np.arange(367))
    for field in ("earth_ssb_km", "moon_geocentric_km"):
        for data, report in ((actual, summary), (expected, target)):
            series = data[field]
            if not np.isfinite(series).all() or (series < 0).any():
                raise ValueError(f"Invalid residuals in {field}")
            v = series[1:]
            stats = report[field]
            np.testing.assert_allclose(
                [stats["day366"], stats["rms"], stats["max_abs"]],
                [v[-1], np.sqrt(np.mean(v*v)), v.max()],
                rtol=1e-12, atol=1e-12,
            )
            if int(np.argmax(v)) + 1 != stats["day_at_max_abs"]:
                raise ValueError(f"Inconsistent day of peak for {field}")
        np.testing.assert_allclose(actual[field], expected[field], atol=ATOL, rtol=0)
        print(f'{field}: RMS {summary[field]["rms"]:.6f} km, '
              f'day 366 {summary[field]["day366"]:.6f} km')
    print("PASS: both series agree with the reference within 1 m on all 367 dates.")


if __name__ == "__main__":
    main()
