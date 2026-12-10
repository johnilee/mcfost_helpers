import numpy as np
import astropy.io.fits as fits
import matplotlib.pyplot as plt
import astropy.units as units
import astropy.constants as const
from matplotlib.colors import LogNorm

# Short script to plot the optical depth map and the tau=1 surface of an MCFOST model
# Needs the ray-traced image to be run with the optical depth options, e.g.:
#     mcfost <file>.para -img 1300 -tau_map -tau=1_surface
# (use -tau_surface <tau> for another value of tau, and change tau_surface_file below)

# Assume you are in the main model directory containing simulation output
path = ''
wl = '1300' # wavelength [microns], as given to -img
tau_map_file = 'tau_map.fits.gz'
tau_surface_file = 'tau=1_surface.fits.gz'

# Inclination and azimuth indices (0 if the model has only one of each)
i = 0
iaz = 0

# Plot relative height z/r for the tau=1 surface (set to False to plot z [AU] instead)
use_z_over_r = True

# Dynamic range of the optical depth colour scale (pixels below max/dynamic_range are not shown)
dynamic_range = 1e6

# Get optical depth map
hdu_tau = fits.open(path+'data_'+wl+'/'+tau_map_file)
tau = hdu_tau[0].data[iaz, i, :, :] # total optical depth along each line of sight, shape (ny, nx)
tau = np.where(tau > 0, tau, np.nan) # 0 means the ray missed the model grid

# Get tau=1 surface
hdu_surf = fits.open(path+'data_'+wl+'/'+tau_surface_file)
surf = hdu_surf[0].data[:, iaz, i, :, :] # position of the surface, shape (3, ny, nx)
x = surf[0] # x [AU], in the model frame (not the sky plane)
y = surf[1] # y [AU]
z = surf[2] # z [AU], height above the disk midplane (observer is on the z > 0 side)

# Pixels where tau=1 is never reached are set to (0, 0, 0) by MCFOST
reached = (x != 0) | (y != 0) | (z != 0)
x = np.where(reached, x, np.nan)
y = np.where(reached, y, np.nan)
z = np.where(reached, z, np.nan)
r = np.sqrt(x**2 + y**2) # cylindrical radius [AU]

# Image axes in arcsec, from the pixel scale in the header (RA increases to the left)
header = hdu_tau[0].header
nx, ny = header['NAXIS1'], header['NAXIS2']
dx = header['CDELT1'] * units.deg.to(units.arcsec) # [arcsec], negative
dy = header['CDELT2'] * units.deg.to(units.arcsec) # [arcsec]
extent = [0.5*nx*abs(dx), -0.5*nx*abs(dx), -0.5*ny*dy, 0.5*ny*dy]
wavelength = header['WAVE'] # [microns]

if use_z_over_r:
    h = z / r
    hlabel = "z / r"
else:
    h = z
    hlabel = "z [AU]"

# Plot the model

fig, axes = plt.subplots(1, 3, figsize=(16, 4.5))

# 1. Optical depth map, with the tau = 1 contour
ax = axes[0]
norm = LogNorm(vmin=np.nanmax(tau)/dynamic_range, vmax=np.nanmax(tau))
plot = ax.imshow(tau, origin='lower', extent=extent, norm=norm, cmap='magma')
ax.contour(tau, levels=[1.0], origin='lower', extent=extent, colors='white', linewidths=0.8)

ax.set_xlabel(r"$\Delta$RA [arcsec]")
ax.set_ylabel(r"$\Delta$Dec [arcsec]")
ax.set_title(r"Optical depth, $\lambda$ = "+str(wavelength)+r" $\mu$m")

cbar = fig.colorbar(plot, ax=ax)
cbar.set_label(r"$\tau$")

# 2. Height of the tau = 1 surface, seen in the image plane
ax = axes[1]
plot = ax.imshow(h, origin='lower', extent=extent, cmap='viridis')

ax.set_xlabel(r"$\Delta$RA [arcsec]")
ax.set_ylabel(r"$\Delta$Dec [arcsec]")
ax.set_title(r"$\tau$ = 1 surface")

cbar = fig.colorbar(plot, ax=ax)
cbar.set_label(hlabel)

# 3. Height of the tau = 1 surface vs radius (one point per image pixel)
ax = axes[2]
ax.scatter(r.ravel(), h.ravel(), s=1, c='k', alpha=0.3, rasterized=True)

ax.set_xlabel("r [AU]")
ax.set_ylabel(hlabel)
ax.set_title(r"$\tau$ = 1 surface")

# Here you can overplot an observed emitting surface on the last panel,
# e.g. z/r vs r measured from channel maps, to compare with the model...

#
#
#

plt.tight_layout()
plt.show()
