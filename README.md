# Projectile Drag Simulator

Simulate a dropped and a launched object with air drag, verify results, then maximize range.

## What it does

| Step | Script | Output |
|------|--------|--------|
| Validate the method | `drop.py` | Error table + terminal velocity check (printed) |
| Simulate and optimize | `2dproj.py` | Best launch angle (printed) + `range_vs_angle.png` |

**Model:** Euler integration with quadratic drag.

**Question answered:** What launch angle gives the longest range, with and without drag?

## Key results (50 m/s launch, k = 0.005)

| Metric | Value | Meaning |
|--------|-------|---------|
| Best angle, no drag | 45° | Matches theoretical value |
| Best angle, drag (5° steps) | 40° | Coarse sweep from 5° to 85° |
| Best angle, drag (1° steps) | 39° | Zoomed in around the peak |
| No-drag range at 45° | 254.9 m | Exact formula gives 255.1 m |

![Range vs. launch angle](range_vs_angle.png)

## Quick start

```
# 1. Install
pip install matplotlib

# 2. Validate the method on a simple 1D drop
python3 drop.py

# 3. Run the 2D projectile launch and angle optimization
python3 2dproj.py
```

You'll see the verification table, the best angles, and a saved plot.

## How it works

### Simulation
- Each time step (dt = 0.01 s): compute acceleration, update velocity, then update position.
- **Drop:** a = -g + k·v² (drag opposes motion).
- **2D:** ax = -k·speed·vx and ay = -g - k·speed·vy, where speed = √(vx² + vy²).
- **Drag constant:** k = ½·ρ·C_d·A/m (a baseball's k-value is roughly 0.007).
- The simulation stops when the object reaches the ground.

### Verification

| Case | Exact formula/solution used |
|------|---------------------|
| Drop, no drag | t = √(2h/g) |
| Drop, drag | t = acosh(e^(kh)) / √(gk) |
| Terminal velocity | v = √(g/k), checked from a 1000 m drop |
| 2D, no drag | range = v²·sin(2θ)/g |
| 2D, drag | No closed form formula exists, so I checked that k = 0 reproduces the exact no-drag result |

### Drop error vs. time step

| dt | No-drag error (s) | Drag error (s) |
|----|-------------------|----------------|
| 0.1 | -0.018 | -0.002 |
| 0.01 | 0.002 | -0.002 |
| 0.001 | 0.0 | 0.0 |

Error shrinks significantly as dt shrinks.

### Terminal velocity check (dropped from h = 1000 m)

| Simulated | Exact |
|-------------------|----------------|
| 44.271 m/s | 44.272 m/s |

### Angle search
- `optimize_angle` runs the simulation from 5° to 85° in 5° steps, then picks the angle with the longest range.
- A second pass uses 1° steps within 5° of the coarse peak for a more accurate output.

## Data and file layout

```
physics-sim/
├── drop.py               # 1D drop: simulate_drop, error_table, terminal_velocity_check
├── 2dproj.py             # 2D projectile: simulate, optimize_angle
├── range_vs_angle.png    # Output plot
└── README.md
```

## Functions

| Function | File | Returns |
|----------|------|---------|
| `simulate_drop(dt, k, h)` | `drop.py` | final velocity, simulated fall time, exact fall time |
| `simulate(deg, launch_speed, k, dt)` | `2dproj.py` | range |
| `optimize_angle(launch_speed, k, dt, start, stop, step)` | `2dproj.py` | angles, ranges, optimal angle |

## Limitations

- Constant drag coefficient and air density (no altitude effects)
- No wind or spin; flat ground; launch from y = 0
- Euler's method is first-order, so error scales roughly with dt
- The range curve is flat near the peak, so 39° vs. 40° differs by very little

## What I Learned

Building the verification taught me just as much as building the simulation. Comparing against exact solutions caught two bugs I'd have missed: a helper function that changed local copies of my variables (so my error table showed the same number for every time step), and a cos used in place of sin for vertical velocity, which only failed at angles other than 45°.

## Next steps

- RK4 integrator compared against Euler
- Realistic drag constants for specific objects
- How the best angle changes with launch speed
- Lift vs. angle of attack for a wing

## Requirements

Python 3.13 (tested), matplotlib
