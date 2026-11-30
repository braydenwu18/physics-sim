import matplotlib.pyplot as plt
import math

#Constants
g = 9.8 #gravity constant (m/s^2)

#Simulation
def simulate_drop(dt, k = 0, h = 100):
    """
    Simulate dropping an object from height h with quadratic drag.

    Parameters:
    dt: time step in seconds
    Precond: dt is a float or int > 0

    k: drag constant (0 means no drag)
    Precond: k is a float or int >= 0

    h: starting height in meters
    Precond: h is a float or int > 0

    Returns: (final velocity, simulated fall time, exact fall time)
    """

    v = 0 #starting velocity (m/s); negative is downwards direction
    t = 0 #starting time (seconds)

    if k == 0:
        t_exact = math.sqrt(2 * h / g) #Exact value (No drag)
    else:
        t_exact = math.acosh(math.exp(k * h)) / math.sqrt(g * k) # Exact value (drag)

    while h > 0:
        drag = k * (v ** 2)
        a = -g + drag
        v = v + a * dt
        h = h + v * dt
        t = t + dt

    return v, t, t_exact

#Verification
def error_table(dt_values, k):

    print('dt, no-drag error, drag error')

    for dt in dt_values:
        v1, t1, t_exact1 = simulate_drop(dt)
        v2, t2, t_exact2 = simulate_drop(dt, k)
        error_nd = t1 - t_exact1
        error_d = t2 - t_exact2

        print(dt, round(error_nd, 3), round(error_d, 3))

def terminal_velocity_check(k, dt = 0.01, h = 1000):

    print('vt, exact vt, percent error')

    v, t, t_exact = simulate_drop(dt, k, h)
    vt = abs(v)
    vt_exact = math.sqrt(g / k)
    error = abs(vt - vt_exact) / vt_exact * 100

    print(round(vt, 3), round(vt_exact, 3), round(error, 3))

#Main
if __name__ == "__main__":

    dt_values = [0.1, 0.01, 0.001]

    error_table(dt_values, 0.007)
    terminal_velocity_check(0.007)

# k = 0.5 * rho * Cd * A / m from standrad drag equation
# i.e. baseball has m = 0.125kg, r = 0.0366m for k = 0.007
