import numpy as np
import astropy.io.fits as fits
import matplotlib.pyplot as plt
import astropy.units as units
import astropy.constants as const

# Short script to plot the vertical gas density and temperature of an MCFOST model
# at a few chosen radii, to show the vertical structure of the disk

# Assume you are in the main model directory containing simulation output
# Temperature comes from the thermal run, the grid and density need: mcfost <file>.para -disk_struct
path = ''

# Radii at which to plot vertical profiles [AU] (the nearest grid column is used)
radii = [10, 50, 100]

# Assume a 2D cylindrical grid (n_az = 1, z > 0 only)
# For a 3D model change the azimuth index 0 in the grid (and add one to T and rho)

# Get grid
grid = fits.getdata(path+'data_disk/grid.fits.gz')
r = grid[0, 0, :, :] # radius [AU], shape (nz, nr)
z = grid[1, 0, :, :] # height [AU], shape (nz, nr)

# Get gas density and temperature
rho_gas = fits.getdata(path+'data_disk/gas_density.fits.gz') # gas density [g/cm3]
T = fits.getdata(path+'data_th/Temperature.fits.gz') # dust temperature [K]

# Plot the model

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharex=True)

for R in radii:

    ir = np.argmin(np.abs(r[0, :] - R)) # index of nearest radial column
    r_col = r[0, ir]
    z_over_r = z[:, ir] / r_col

    label = "r = %.1f AU" % r_col

    axes[0].plot(z_over_r, rho_gas[:, ir], label=label)
    axes[1].plot(z_over_r, T[:, ir], label=label)

axes[0].set_yscale('log')
axes[0].set_xlabel("z / r")
axes[0].set_ylabel(r"Gas density [g cm$^{-3}$]")
axes[0].legend()

axes[1].set_xlabel("z / r")
axes[1].set_ylabel("Temperature [K]")

# Here you can overplot other profiles to compare,
# e.g. a Gaussian with your expected scale height...

#
#
#

plt.tight_layout()
plt.show()
