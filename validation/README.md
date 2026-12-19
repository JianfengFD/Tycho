# Figure 2 · A year of Earth and Moon orbits

This example compares a forward integration with [JPL DE440s](https://ssd.jpl.nasa.gov/doc/de440_de441.html).
It starts from a single epoch, **1 January 2020**, and predicts 366 days
without fitting later positions. It runs locally, outside the challenge.
No token, server connection or entrant ZIP is needed. The only external input
after installation is the public ephemeris.

![Earth and Moon position errors over 366 days](reference/solar_accuracy.png)

| 3D position residual relative to DE440s | RMS on days 1–366 | Day 366 |
|---|---:|---:|
| Earth relative to the Solar System barycentre | 0.055 km | 0.140 km |
| Moon relative to Earth | 0.333 km | 0.569 km |

The [daily residuals](reference/solar_accuracy.csv) and [summary](reference/solar_accuracy.json)
are provided for inspection. These are differences from a fitted ephemeris, not
direct observations or an error bound for the integrator alone. The benchmark
uses IAS15 with different force laws; this calibration does not disclose or test
the hidden worlds.

## Reproduce the calculation

Use Python 3.12 in a fresh environment. A C compiler may be needed to build
REBOUNDx (on macOS, install the Xcode Command Line Tools). From the repository
root on macOS or Linux:

```sh
cd validation
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
curl -fL https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp -o de440s.bsp
python solar_accuracy.py --de440s de440s.bsp
python check_results.py
python plot_accuracy.py
```

If you already have the [DE440s kernel](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp),
skip the download and pass its path to `--de440s`. The program checks its SHA-256
digest. On Windows, use a Linux environment such as WSL for the commands above.

- `solar_accuracy.py` writes `solar_accuracy.csv` and `solar_accuracy.json` next to the script.
- `check_results.py` checks the dates, recomputes the statistics and compares
  both daily curves against the published series. Its 1 m tolerance allows for
  small differences across builds; it is not the predicted orbital error.
- `plot_accuracy.py` creates `solar_accuracy.pdf` without a graphical desktop.
  To plot only, install NumPy and Matplotlib, copy `reference/solar_accuracy.csv`
  into this directory and run the plot script.

Rerunning replaces local outputs. The files under `reference/` remain unchanged.

## Protocol

- Start at 2020-01-01 00:00 UTC. The two-part TDB epoch in the script was
  computed with Skyfield 1.49. Sample at elapsed TDB days 0 to 366.
  DE440s supplies the epoch states. Later ephemeris values enter evaluation
  only; no resets or fitted positions. Compare geometric positions in
  ICRF-aligned axes. DE440s is an ephemeris fitted to observations.
- Include the Sun, eight planets, the Moon and the Pluto system. Use system
  barycentres and system GM for Mars, the giant planets and Pluto. The Earth
  is SPK 0→3 plus 3→399; the geocentric Moon is 3→301 minus 3→399. Use the
  [DE440 mass parameters](https://ssd.jpl.nasa.gov/astro_par.html) in the script.
  One AU = 149,597,870.7 km and one day = 86,400 s.
- Propagate with IAS15 (epsilon 1e-12, initial step 0.125 d).
  REBOUNDx `gr_full` applies first post-Newtonian terms to all bodies,
  with c = 299,792.458 km/s. The `gravitational_harmonics` effect uses
  Earth's fixed pole along ICRF +z, equatorial radius 6378.1363 km,
  J2 = 1.08262668e-3 and J4 = −1.61962159137e-6.
- Plot the norm of each three-dimensional position residual. Compute the
  RMS over days 1–366. Labels show day 366, not the peak. The calibration
  tests the propagation with this physical model over one year, not the
  altered force laws of the benchmark worlds.

## References

D. Tamayo et al., [REBOUNDx](https://doi.org/10.1093/mnras/stz2870), *MNRAS* **491**, 2885–2901 (2020). See also the [force documentation](https://reboundx.readthedocs.io/en/latest/effects.html).

R. S. Park et al., [The JPL Planetary and Lunar Ephemerides DE440 and DE441](https://doi.org/10.3847/1538-3881/abd414),
*Astronomical Journal* **161**, 105 (2021).

H. Rein and D. S. Spiegel, [IAS15: a fast, adaptive, high-order integrator for gravitational dynamics, accurate to machine precision over a billion orbits](https://doi.org/10.1093/mnras/stu2164),
*MNRAS* **446**, 1424–1437 (2015).
