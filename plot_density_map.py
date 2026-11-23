import numpy as np
import astropy.io.fits as fits
import matplotlib.pyplot as plt
import astropy.units as units
import astropy.constants as const
from matplotlib.colors import LogNorm

# Short script to plot the gas and dust density of an MCFOST model in the (r, z) plane
# Needs the disk structure files, made with: mcfost <file>.para -disk_struct

# Assume you are in the main model directory containing simulation output
path = ''

# Plot relative height z/r on the y-axis (set to False to plot z [AU] instead)
use_z_over_r = True

# Dynamic range of the colour scale (cells below max/dynamic_range are not shown)
dynamic_range = 1e8

# Assume a 2D cylindrical grid (n_az = 1, z > 0 only)
# For a 3D model change the azimuth index 0 in the grid (and add one to the densities)

# Get grid
grid = fits.getdata(path+'data_disk/grid.fits.gz')
r = grid[0, 0, :, :] # radius [AU], shape (nz, nr)
z = grid[1, 0, :, :] # height [AU], shape (nz, nr)

# Get densities
hdu_gas = fits.open(path+'data_disk/gas_density.fits.gz')
hdu_dust = fits.open(path+'data_disk/dust_mass_density.fits.gz')

rho_gas = hdu_gas[0].data # gas mass density [g/cm3], shape (nz, nr)
rho_dust = hdu_dust[0].data # dust mass density [g/cm3], shape (nz, nr)

# Check units, if none fall back to g/cm3
density_unit = hdu_gas[0].header.get('UNIT', 'g.cm^-3')

if use_z_over_r:
    y = z / r
    ylabel = "z / r"
else:
    y = z
    ylabel = "z [AU]"

# Plot the model

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharey=True)

for ax, rho, name in zip(axes, [rho_gas, rho_dust], ["Gas", "Dust"]):

    norm = LogNorm(vmin=rho.max()/dynamic_range, vmax=rho.max())
    plot = ax.pcolormesh(r, y, rho, norm=norm, shading='auto')

    ax.set_xscale('log')
    ax.set_xlabel("r [AU]")
    ax.set_title(name)

    cbar = fig.colorbar(plot, ax=ax)
    cbar.set_label(name+" density ["+density_unit+"]")

axes[0].set_ylabel(ylabel)

# Here you can overplot other quantities on the density maps,
# e.g. contours of temperature or a surface z = H(r)...

#
#
#

plt.tight_layout()
plt.show()
