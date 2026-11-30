import matplotlib.pyplot as plt
import math

#Constants
g = 9.8 #gravity constant (m/s^2)

def simulate(deg, launch_speed, k = 0, dt = 0.01):

    angle = math.radians(deg)
    x = 0
    y = 0
    vx = launch_speed * math.cos(angle)
    vy = launch_speed * math.sin(angle)

    while y >= 0:
        speed = math.sqrt(vx ** 2 + vy ** 2)
        ax = - k * speed * vx
        ay = -g - k * speed * vy
        vx = vx + ax * dt
        vy = vy + ay * dt
        x = x + vx * dt
        y = y + vy * dt

    return x

def error(launch_speed, dt = 0.01): #no drag
    print('angle, simulated range, exact range, percent error')
    for deg in [15, 30, 45, 60, 75]:
        angle = math.radians(deg)
        x_exact = launch_speed ** 2 * math.sin(2 * angle) / g
        x = simulate(angle, launch_speed, 0, dt)
        error = abs(x - x_exact) / x_exact * 100

        print(angle, round(x, 3), round(x_exact, 3), round(error, 3))

def optimize_angle(launch_speed, k, dt = 0.01, start = 5, stop = 90, step = 5):
    ranges = []
    angles = list(range(start, stop, step))
    for deg in angles:
        ranges.append(simulate(deg, launch_speed, k, dt))

    max_range = max(ranges)
    optimal_angle = angles[ranges.index(max_range)]

    return angles, ranges, optimal_angle

if __name__ == '__main__':
    launch_speed = 50
    k = 0.007

    print('Check:', round(simulate(45, launch_speed), 3), 'm')

    angles, range0, optimal0 = optimize_angle(launch_speed, 0)
    angles, range1, optimal1 = optimize_angle(launch_speed, k)
    anglesf, rangef, optimalf = optimize_angle(launch_speed, k, start = optimal1 - 5, stop = optimal1 + 6, step = 1)
    print('Optimal angle (no drag):', optimal0)
    print('Optimal angle (with drag):', optimal1)
    print('Optimal fine angle (with drag):', optimalf)

    plt.plot(angles, range0, label = 'no drag')
    plt.plot(angles, range1, label = 'drag')
    plt.xlabel('Launch angle (deg)')
    plt.ylabel('Range (m)')
    plt.legend()
    plt.savefig('range_vs_angle.png')
    plt.show()

    # k = 0.5 * rho * Cd * A / m from standard drag equation
    # i.e. baseball has m = 0.125kg, r = 0.0366m for k = 0.007
