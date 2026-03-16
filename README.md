# Satellite Trajectory Analysis

This project provides an interactive Python tool for visualizing satellite orbits and analyzing orbital parameters.

The application allows users to modify the six classical Keplerian elements and observe their effect on the satellite trajectory in real time.

---

## Features

• Interactive graphical interface (Tkinter)

• 3D visualization of satellite orbits

• Satellite altitude propagation using real TLE data

• Export of orbital parameters to CSV

• Adjustable orbital elements using sliders

---

## Example Interface

![GUI Example](gui_example.png)

---

## Installation

Clone the repository and install the required libraries:

pip install -r requirements.txt

---

## Usage

Run the application with:

Satellite_trajectory_analysis.py

The GUI allows users to adjust orbital parameters and visualize the resulting orbit.

---

## Scientific Background

Satellite trajectories can be described using six Keplerian elements:

• Semi-major axis (a)  
• Eccentricity (e)  
• Inclination (i)  
• Right Ascension of Ascending Node (RAAN)  
• Argument of Perigee (ω)  
• Mean Anomaly (ν)

The altitude propagation uses Two-Line Element (TLE) data and the SGP4 orbit propagation model commonly used in satellite tracking.

---

## Author

Simone Muscolino  
Aerospace Engineering
