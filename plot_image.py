import numpy as np
import astropy.io.fits as fits
import matplotlib.pyplot as plt
import astropy.units as units
import astropy.constants as const

# Short script to grab and plot an image from an MCFOST model
# Useful if you want to change units and compare with observations 

# Assume you are in the main model directory containing simulation output
path = ''
hdu = fits.open(path+'data_1.3/RT.fits.gz')

# Assume model has only one inclination, azimuth angle, and image contribution

# Get data
im = hdu[0].data # integrated flux

# Check units, if non fall back to W/m2/pixel
flux_unit = hdu[0].header.get('BUNIT', 'W/m2/pixel') 

# Strip to only relevant axes
image = np.squeeze(im)

# Plot the model

fig, ax = plt.subplots()

plot = ax.imshow(image, origin='lower')

ax.set_xlabel("x [pixel]")
ax.set_ylabel("y [pixel]")

cbar = fig.colorbar(plot, ax=ax)
cbar.set_label("Flux ["+flux_unit+"]")

# Here you can define an observed image at the same wavelength
# and plot to compare your model with the observed image...

#
#
#

plt.show()






