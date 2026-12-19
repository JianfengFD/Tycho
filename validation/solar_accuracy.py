"""Fig. 2: advance the 11-body Solar System from one JPL DE440s epoch.

No benchmark data, participant files or competition credentials are used.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from jplephem.spk import SPK
import rebound
import reboundx

HERE = Path(__file__).resolve().parent
AU = 149_597_870.7  # km
# Two-part TDB Julian date of 2020 January 1 00:00 UTC, from Skyfield 1.49.
JD0, FRACTION = 2458849., 0.5008007395831582
DAYS = np.arange(367, dtype=float)
NAMES = "Sun Mercury Venus Earth Mars Jupiter Saturn Uranus Neptune Moon Pluto".split()
# JPL DE440 GM in km^3/s^2. Mars and the outer planets use system masses.
GM = np.array([132_712_440_041.279419, 22031.868551, 324858.592000, 398600.435507,
               42828.375816, 126712764.100000, 37940584.841800, 5794556.400000,
               6836527.100580, 4902.800118, 975.5])
MU = GM * 86400.**2 / AU**3
EARTH, MOON = NAMES.index("Earth"), NAMES.index("Moon")
KERNEL_SHA256 = "c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2"


def reference(kernel):
    """Use the initial state for propagation; reserve all later vectors for evaluation."""
    with SPK.open(str(kernel)) as e:
        def initial(a, b):
            x, v = e[a, b].compute_and_differentiate(JD0, FRACTION)
            return np.r_[x, v]

        y = np.array([initial(0, k) for k in (10, 1, 2, 3, 4, 5, 6, 7, 8, 3, 9)])
        y[EARTH] += initial(3, 399)
        y[MOON] += initial(3, 301)
        t = (JD0, FRACTION + DAYS)
        geo = e[3, 399].compute(*t)
        earth = (e[0, 3].compute(*t) + geo).T
        lunar = (e[3, 301].compute(*t) - geo).T
    return y / AU, earth, lunar


def propagate(initial):
    """IAS15 in the unshifted ICRF-aligned barycentric frame of DE440s."""
    if (rebound.__version__, reboundx.__version__) != ("4.6.0", "4.6.2"):
        raise RuntimeError("Requires rebound==4.6.0 and reboundx==4.6.2")
    sim = rebound.Simulation()
    sim.G = float(MU[0])
    sim.integrator = "ias15"
    sim.dt = 0.125
    sim.ri_ias15.epsilon = 1.e-12
    for mu, (x, y, z, vx, vy, vz) in zip(MU, initial, strict=True):
        sim.add(m=mu/MU[0], x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)
    extras = reboundx.Extras(sim)
    gr = extras.load_force("gr_full")
    gr.params["c"] = 299792.458 * 86400. / AU
    extras.add_force(gr)
    harmonics = extras.load_force("gravitational_harmonics")
    extras.add_force(harmonics)
    params = sim.particles[EARTH].params
    params["R_eq"] = 6378.1363 / AU
    params["J2"] = 1.08262668e-3
    params["J4"] = -1.61962159137e-6
    params["Omega"] = rebound.Vec3d(0., 0., 1.)
    positions = []
    for t in DAYS:
        if t:
            sim.integrate(float(t), exact_finish_time=1)
        positions.append([sim.particles[i].xyz for i in (EARTH, MOON)])
    earth, moon = np.asarray(positions).transpose(1, 0, 2) * AU
    return earth, moon - earth


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--de440s", type=Path, required=True, help="JPL de440s.bsp kernel")
    opt = p.parse_args()
    if sha256(opt.de440s.read_bytes()).hexdigest() != KERNEL_SHA256:
        raise ValueError("DE440s kernel differs from the validated version")
    y, earth_ref, moon_ref = reference(opt.de440s)
    earth, moon = propagate(y)
    rows = dict(day_tdb=DAYS,
                earth_ssb_km=np.linalg.norm(earth - earth_ref, axis=1),
                moon_geocentric_km=np.linalg.norm(moon - moon_ref, axis=1))
    np.savetxt(HERE / "solar_accuracy.csv", np.column_stack(list(rows.values())),
               delimiter=",", fmt="%.17g", header=",".join(rows), comments="")
    out = {}
    for key, vec in list(rows.items())[1:]:
        assert vec[0] < 1.e-6 and np.isfinite(vec).all()
        v = vec[1:]
        out[key] = dict(day366=float(v[-1]), rms=float(np.mean(v**2)**.5),
                        max_abs=float(abs(v).max()), day_at_max_abs=int(abs(v).argmax()+1))
    print(json.dumps(out, indent=2))
    (HERE / "solar_accuracy.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
