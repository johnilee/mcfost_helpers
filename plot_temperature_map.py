import numpy as np
import astropy.io.fits as fits
import matplotlib.pyplot as plt
import astropy.units as units
import astropy.constants as const
from matplotlib.colors import LogNorm

# Short script to plot the dust temperature of an MCFOST model in the (r, z) plane
# Gas density contours are overplotted to show where the mass is

# Assume you are in the main model directory containing simulation output
# Temperature comes from the thermal run, the grid and density need: mcfost <file>.para -disk_struct
path = ''

# Plot relative height z/r on the y-axis (set to False to plot z [AU] instead)
use_z_over_r = True

# Gas density contour levels, in decades below the maximum density
contour_decades = [1, 2, 3, 4, 5, 6]

# Assume a 2D cylindrical grid (n_az = 1, z > 0 only)
# For a 3D model change the azimuth index 0 in the grid (and add one to T and rho)

# Get grid
grid = fits.getdata(path+'data_disk/grid.fits.gz')
r = grid[0, 0, :, :] # radius [AU], shape (nz, nr)
z = grid[1, 0, :, :] # height [AU], shape (nz, nr)

# Get temperature and gas density
T = fits.getdata(path+'data_th/Temperature.fits.gz') # dust temperature [K], shape (nz, nr)
rho_gas = fits.getdata(path+'data_disk/gas_density.fits.gz') # gas density [g/cm3], shape (nz, nr)

if use_z_over_r:
    y = z / r
    ylabel = "z / r"
else:
    y = z
    ylabel = "z [AU]"

# Plot the model

fig, ax = plt.subplots()

plot = ax.pcolormesh(r, y, T, norm=LogNorm(), cmap='inferno', shading='auto')

levels = np.sort(rho_gas.max() / 10.0**np.array(contour_decades))
ax.contour(r, y, rho_gas, levels=levels, colors='white', linewidths=0.7)

ax.set_xscale('log')
ax.set_xlabel("r [AU]")
ax.set_ylabel(ylabel)

cbar = fig.colorbar(plot, ax=ax)
cbar.set_label("Temperature [K]")

# Here you can overplot other quantities on the temperature map,
# e.g. a contour of a condensation temperature such as T = 20 K for CO freeze-out...

#
#
#

plt.show()
