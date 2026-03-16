"""
Satellite Trajectory Analysis
Author: Simone Muscolino

Interactive GUI tool to visualize satellite trajectories and altitude
propagation using Keplerian elements and TLE data.
"""

import tkinter as tk
from tkinter import ttk
import csv
import numpy as np
import matplotlib.pyplot as plt

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from sgp4.api import Satrec, jday
from PyAstronomy import pyasl
import sv_ttk


# -------------------------------------------------
# GUI INITIALIZATION
# -------------------------------------------------

root = tk.Tk()
root.title("Satellite Trajectory Analysis")
root.geometry("1200x800")

sv_ttk.set_theme("dark")
plt.style.use("dark_background")

style = ttk.Style()
style.configure("Margin.TLabel", padding=(0, 20, 0, 5))
style.configure("TButton", padding=(10, 10))


# -------------------------------------------------
# FRAME STRUCTURE
# -------------------------------------------------

left_frame = tk.Frame(root)
right_frame = tk.Frame(root)

left_frame.pack(side="left", fill="both", expand=True)
right_frame.pack(side="right", fill="both", expand=True)


# -------------------------------------------------
# SLIDERS FOR KEPLERIAN ELEMENTS
# -------------------------------------------------

def create_slider(label, frm, minv, maxv, resolution=None):
    ttk.Label(frm, text=label, style="Margin.TLabel").pack()

    slider = tk.Scale(
        frm,
        from_=minv,
        to=maxv,
        resolution=resolution if resolution else 1,
        orient=tk.HORIZONTAL,
        length=350
    )
    slider.pack()
    return slider


semi_major_axis = create_slider("Semi-major axis (km)", right_frame, 2000, 50000)
eccentricity = create_slider("Eccentricity", right_frame, 0, 1, 0.01)
inclination = create_slider("Inclination (deg)", right_frame, 0, 360)
raan = create_slider("RAAN (deg)", right_frame, 0, 360)
arg_perigee = create_slider("Argument of Perigee (deg)", right_frame, 0, 360)
mean_anomaly = create_slider("Mean Anomaly (deg)", right_frame, 0, 360)


# default values
semi_major_axis.set(10000)
eccentricity.set(0.1)
inclination.set(45)
raan.set(30)
arg_perigee.set(10)
mean_anomaly.set(10)


# -------------------------------------------------
# ALTITUDE PROPAGATION (SGP4)
# -------------------------------------------------

def plot_altitude():

    tle1 = "1 25544U 98067A   21257.91276829  .00000825  00000-0  24323-4 0  9990"
    tle2 = "2 25544  51.6461  89.6503 0003031 120.4862 259.0942 15.48881082307117"

    satellite = Satrec.twoline2rv(tle1, tle2)

    times = np.linspace(0, 24*3600, 200)

    altitudes = []

    for t in times:

        jd, fr = jday(2024, 4, 1, 0, 0, t)
        e, r, v = satellite.sgp4(jd, fr)

        altitude = np.sqrt(r[0]**2 + r[1]**2 + r[2]**2) - 6378
        altitudes.append(altitude)

    fig = Figure(figsize=(6,3), dpi=100)
    canvas = FigureCanvasTkAgg(fig, master=left_frame)

    ax = fig.add_subplot(111)
    ax.plot(times/3600, altitudes)
    ax.set_xlabel("Time (hours)")
    ax.set_ylabel("Altitude (km)")
    ax.set_title("Satellite Altitude Over Time")
    ax.grid(True)

    canvas.get_tk_widget().pack(pady=10)
    canvas.draw()


# -------------------------------------------------
# ORBIT VISUALIZATION
# -------------------------------------------------

fig_orbit = Figure(figsize=(6,3), dpi=100)
canvas_orbit = FigureCanvasTkAgg(fig_orbit, master=left_frame)
canvas_orbit.get_tk_widget().pack(pady=10)


def visualize_orbit():

    a = semi_major_axis.get()
    e = eccentricity.get()
    i = inclination.get()
    o = raan.get()
    w = arg_perigee.get()

    orbit = pyasl.KeplerEllipse(a=a, per=1, e=e, Omega=o, i=i, w=w)

    t = np.linspace(0,4,300)
    pos = orbit.xyzPos(t)

    fig_orbit.clear()
    ax = fig_orbit.add_subplot(111, projection="3d")

    ax.plot(0,0,0,"bo",label="Earth")
    ax.plot(pos[:,0], pos[:,1], pos[:,2], label="Orbit")

    ax.set_title("3D Orbit Visualization")
    ax.legend()

    canvas_orbit.draw()


# -------------------------------------------------
# EXPORT CSV
# -------------------------------------------------

def export_csv():

    with open("orbit_parameters.csv","w",newline="") as f:

        writer = csv.writer(f)

        writer.writerow(["a","e","i","RAAN","omega","M"])

        writer.writerow([
            semi_major_axis.get(),
            eccentricity.get(),
            inclination.get(),
            raan.get(),
            arg_perigee.get(),
            mean_anomaly.get()
        ])


# -------------------------------------------------
# BUTTONS
# -------------------------------------------------

ttk.Button(right_frame, text="Visualize Orbit", command=visualize_orbit).pack(pady=10)

ttk.Button(right_frame, text="Plot Altitude", command=plot_altitude).pack(pady=10)

ttk.Button(right_frame, text="Export Parameters (CSV)", command=export_csv).pack(pady=10)


root.mainloop()
