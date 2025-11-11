'''
Positioning and Location Based Services
A.A. 2023/2024
Exercise 2:  GPS orbits computation

Marianna Alghisi

References:
    - http://www.navipedia.net/index.php/Clock_Modelling
    - http://www.ajgeomatics.com/SatelliteOrbitsRev0828-2010.pdf
    - http://www.navipedia.net/index.php/GPS_and_Galileo_Satellite_Coordinates_Computation
'''

# Import all the required libraries and external script containing the functions

import math
import numpy as np
import matplotlib.pyplot as plt
import functions as fn

# Load Almanac of satellite SVN 63, PRN 01 (Block IIR) for 2016

# Create a list containing all the epochs
t_start
t_end
t_step
t = list(range(t_start, t_end, t_step))

'''
1) Compute clock offsets and plot it
'''
# Tip: use a loop on t and append the elements to a list
clock_offsets = []

# plot
fig, ax = plt.subplots(figsize=(10,6))
ax.set(xlabel='Seconds in a day', ylabel='Clock-offset', title = )
ax.plot(t, clock_offsets, '-', color='blue')

'''
2) Compute the position of the satellite in Cartesian ITRF [X, Y, Z]
'''
coord_ORS
coord_ITRF

for Dt in t:
	# Compute psi
	# Compute radius r
	# Compute the coordinates of the satellite in ORS and store it in coord_ORS
	xORS
    yORS
    zORS = 0
    # Compute rotation angles omega, i, OMEGA
    omega
    i
    OMEGA
    # Compute the rotation matrices required to transform from ORS to ITRF
    # R(-omega(t))
    Romega
    # R(-i(t))
    Ri
    # R(OMEGA(t))
    RO
    # Final rotation matrix R
    R = np.dot(np.dot(Ro, Ri), Romega)
    # Compute the coordinates of the satellites in ITRF and store it in coord_ORS

'''
3) Convert satellite's coordinates from global cartesian [X, Y, Z] to godetic [latitude, longitude, height]
'''
# Tip: You can use the cartesian to geodetic function that you implemented for the first exercise
coord_geod
# Create 3 lists containing the values of Latitude, Longitude and Height
# Compute the average radius
r_av

'''
4) Plot satellite's daily trajectory with basemap
'''
# EXAMPLE OF PLOTTING THE GROUNDTRACK
# REQUIRED LIBRARIES FOR THIS SOLUTION: pandas and geopandas
import pandas as pd
import geopandas as gpd

# Realize a dataframe containing satellite coordinates
df = pd.DataFrame
df['time'] = t
df['Latitude'] = #your variable: List containing latitude values
df['Longitude'] = #your variables

# Transform the DataFrame in a GeoDataFrame
gdf = gpd.GeoDataFrame(df, geometry=gpd.points_from_xy(df.lon, df.lat), crs = 3857)

# Load the basemap
world = gpd.read_file('world/world.shp')

# Plot the trajectory with world basemap
fig, ax = plt.subplots (figsize = (15,15))
world.plot(ax=ax)
ax.set(xlabel='Longitude', ylabel='Latitude', title='Satellite daily trajectory')
gdf.plot(ax = ax, marker='o', color='red')
'''
5) Plot height of the satellite 
'''
mean_h = #average value of the sat heights in KM
fig, ax = plt.subplots(figsize=(10,6))
ax.set(xlabel='seconds in one day (00:00 - 23:59 = 86400 sec)', ylabel='[km]', title='ellipsoidic height variations [km] around mean height = '+str(mean_h)+' [km]')
ax.plot(t, your_variables_heights_in_km, '-', color='blue')
'''
6) Print on a text file the results
'''




