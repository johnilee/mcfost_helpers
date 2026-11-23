import numpy as np
import astropy.io.fits as fits
import matplotlib.pyplot as plt
import astropy.units as units
import astropy.constants as const

# Short script to plot the surface density and midplane temperature of an MCFOST model
# Useful if you want to compare the model with observed radial profiles

# Assume you are in the main model directory containing simulation output
# Temperature comes from the thermal run, the grid and density need: mcfost <file>.para -disk_struct
path = ''

# Assume a 2D cylindrical grid (n_az = 1, z > 0 only)
# For a 3D model change the azimuth index 0 in the grid (and add one to T and rho)

# Get grid
grid = fits.getdata(path+'data_disk/grid.fits.gz')
r = grid[0, 0, :, :] # radius [AU], shape (nz, nr)
z = grid[1, 0, :, :] # height [AU], shape (nz, nr)

volume = fits.getdata(path+'data_disk/volume.fits.gz') # cell volume [AU3], shape (nz, nr)

# Get densities and temperature
rho_gas = fits.getdata(path+'data_disk/gas_density.fits.gz') # gas density [g/cm3]
rho_dust = fits.getdata(path+'data_disk/dust_mass_density.fits.gz') # dust density [g/cm3]
T = fits.getdata(path+'data_th/Temperature.fits.gz') # dust temperature [K]

au_cm = const.au.cgs.value # 1 AU in cm

# Surface density: integrate rho over z in each radial column
# Only z > 0 is stored, so multiply by 2 to include both halves of the disk
dz = np.gradient(z, axis=0) * au_cm # cell height [cm]
sigma_gas = 2 * np.sum(rho_gas * dz, axis=0) # [g/cm2]
sigma_dust = 2 * np.sum(rho_dust * dz, axis=0) # [g/cm2]

radius = r[0, :] # radius of each column [AU]
T_mid = T[0, :] # midplane temperature, from the cells closest to z = 0 [K]

# Total mass as a sanity check against the .para file
# (volume.fits already includes both halves of the disk, so no factor 2 here)
msun_g = const.M_sun.cgs.value
vol_cm3 = volume * au_cm**3
M_gas = np.sum(rho_gas * vol_cm3) / msun_g
M_dust = np.sum(rho_dust * vol_cm3) / msun_g

print("Total gas mass  = %.3e Msun" % M_gas)
print("Total dust mass = %.3e Msun" % M_dust)
print("Gas-to-dust ratio = %.1f" % (M_gas / M_dust))

# Plot the model

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

ax = axes[0]
ax.plot(radius, sigma_gas, label="Gas")
ax.plot(radius, sigma_dust, label="Dust")
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlabel("r [AU]")
ax.set_ylabel(r"Surface density $\Sigma$ [g cm$^{-2}$]")
ax.legend()

ax = axes[1]
ax.plot(radius, T_mid)
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlabel("r [AU]")
ax.set_ylabel("Midplane temperature [K]")

# Here you can define observed radial profiles (e.g. from ALMA)
# and overplot to compare your model...

#
#
#

plt.tight_layout()
plt.show()
