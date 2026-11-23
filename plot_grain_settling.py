import numpy as np
import astropy.io.fits as fits
import matplotlib.pyplot as plt
import astropy.units as units
import astropy.constants as const

# Short script to plot the vertical distribution of different grain sizes in an MCFOST model
# Useful to see how strongly large grains are settled towards the midplane

# Assume you are in the main model directory containing simulation output
# Needs the disk structure files, made with: mcfost <file>.para -disk_struct
path = ''

# Grain sizes to plot [microns] (the nearest grain size bin is used)
grain_sizes_to_plot = [1, 100, 1000]

# Radius at which to plot vertical profiles [AU] (the nearest grid column is used)
r_ref = 50

# Assume a 2D cylindrical grid (n_az = 1, z > 0 only)
# For a 3D model change the azimuth index 0 in the grid (and add one to the densities)

# Get grid
grid = fits.getdata(path+'data_disk/grid.fits.gz')
r = grid[0, 0, :, :] # radius [AU], shape (nz, nr)
z = grid[1, 0, :, :] # height [AU], shape (nz, nr)

# Get grain sizes and densities
a = fits.getdata(path+'data_disk/grain_sizes.fits.gz') # grain size [microns], shape (n_grains)
n_dust = fits.getdata(path+'data_disk/dust_particle_density.fits.gz') # [part/m3 per size bin], shape (n_grains, nz, nr)
rho_gas = fits.getdata(path+'data_disk/gas_density.fits.gz') # gas density [g/cm3], shape (nz, nr)

radius = r[0, :] # radius of each column [AU]

# Density-weighted rms height of each column, H = sqrt( sum(n z^2) / sum(n) )
# For a Gaussian profile exp(-z^2 / 2H^2) this is exactly the scale height H
# Note: H cannot be resolved below about the height of the first z cell, so strongly
# settled (large) grains can all sit on the same floor value. Increase nz to resolve them.
def scale_height(n):
    return np.sqrt(np.sum(n * z**2, axis=0) / np.sum(n, axis=0))

H_gas = scale_height(rho_gas) # gas scale height [AU]

ir = np.argmin(np.abs(radius - r_ref)) # index of nearest radial column

# Plot the model

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

for size in grain_sizes_to_plot:

    ia = np.argmin(np.abs(a - size)) # index of nearest grain size bin
    n = n_dust[ia, :, :]

    label = r"a = %.3g $\mu$m" % a[ia]

    # Vertical profile at r_ref, normalised to its midplane value
    profile = n[:, ir] / n[0, ir]
    axes[0].plot(z[:, ir] / radius[ir], profile, label=label)

    # Scale height as a function of radius
    axes[1].plot(radius, scale_height(n) / radius, label=label)

axes[0].plot(z[:, ir] / radius[ir], rho_gas[:, ir] / rho_gas[0, ir], 'k--', label="Gas")
axes[1].plot(radius, H_gas / radius, 'k--', label="Gas")

axes[0].set_yscale('log')
axes[0].set_ylim(1e-6, 2)
axes[0].set_xlabel("z / r")
axes[0].set_ylabel("Normalised number density")
axes[0].set_title("r = %.1f AU" % radius[ir])
axes[0].legend()

axes[1].set_xscale('log')
axes[1].set_yscale('log')
axes[1].set_xlabel("r [AU]")
axes[1].set_ylabel("H / r")
axes[1].legend()

# Here you can overplot other estimates of the dust scale height to compare,
# e.g. values measured from edge-on or inclined observations...

#
#
#

plt.tight_layout()
plt.show()
