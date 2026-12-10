Series of scripts to help plot / analyse output from MCFOST

Each script is a short, editable starting point. Run it from the main model directory
(the one containing `data_th/`, `data_disk/`, ...), or set `path` at the top of the script.

## Observables
- `plot_SED.py` - SED in Jy vs mm, from `data_th/sed_rt.fits.gz`
- `plot_image.py` - image at one wavelength, from `data_<wl>/RT.fits.gz`
- `plot_optical_depth.py` - optical depth map and tau=1 surface (height in the image plane, and z/r vs r),
  from `data_<wl>/tau_map.fits.gz` and `data_<wl>/tau=1_surface.fits.gz`.
  Made with `mcfost <file>.para -img <wl> -tau_map -tau=1_surface`

## Disk structure
These need the disk structure files, made with `mcfost <file>.para -disk_struct`.
The temperature comes from the normal thermal run (`data_th/Temperature.fits.gz`).
All assume a 2D cylindrical grid (n_az = 1).

- `plot_density_map.py` - gas and dust density in the (r, z) plane
- `plot_temperature_map.py` - temperature in the (r, z) plane, with gas density contours
- `plot_radial_profiles.py` - gas and dust surface density, and midplane temperature, vs r (also prints the total masses)
- `plot_vertical_profiles.py` - gas density and temperature vs z/r at chosen radii
- `plot_grain_settling.py` - vertical profiles and scale height H/r for chosen grain sizes, compared with the gas
