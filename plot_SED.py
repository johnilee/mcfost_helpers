import numpy as np
import astropy.io.fits as fits
import matplotlib.pyplot as plt
import astropy.units as units
import astropy.constants as const

# Short script to grab and plot the SED from an MCFOST model
# Useful if you want to change units and compare with observations 

# Assume you are in the main model directory containing simulation output
path = ''
hdu = fits.open(path+'data_th/sed_rt.fits.gz')

# Assume model has only one inclination index i and azimuth angle index iaz
i = 0
iaz = 0

# Get data
fl = hdu[0].data # integrated flux [W/m2]
wl = hdu[1].data # wavelength [microns]

# Strip to only relevant axes
fl = fl[:, iaz, i, :]
fl = fl[0,:]

nuFnu = fl # integrated flux nuFnu [W/m2]
wave = wl # wavelength lambda [micron]

# Generally want to work in flux density (Jy) and wavelength (mm)... 

# Convert from W/m2 to Jy            
# ν = c/λ, where c = 3e14 μm/s
nu = 3e14 / wave  # frequency in Hz
flux = 1e26 * nuFnu / nu # flux density in Jy

wave = wave * 1e-3 # wavelength in mm 

# Plot the model

fig, ax = plt.subplots()

ax.plot(wave, flux)

ax.set_yscale('log')
ax.set_xscale('log')

ax.set_xlabel("Wavelength [mm]")
ax.set_ylabel("Flux Density [Jy]")

# Here you can define arrays of observed fluxes at different wavelengths
# and overplot to compare your model with the observed SED...

#
#
#

plt.show()









