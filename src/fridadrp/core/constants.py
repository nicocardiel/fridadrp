#
# Copyright 2026 Universidad Complutense de Madrid
#
# This file is part of FRIDA DRP
#
# SPDX-License-Identifier: GPL-3.0-or-later
# License-Filename: LICENSE.txt
#

"""Detector and IFU geometry, slice numbering and instrument configuration constants.

This module must not import from other modules of `fridadrp.core`, since
those modules import their constants from here (importing them here would
create a circular import). All the constants are re-exported by
`fridadrp.core`.

Important: Every new constant must be imported in
`fridadrp/core/__init__.py` and added to its `__all__` list so that
it can be imported directly from `fridadrp.core`.
"""

from astropy.units import Quantity
import astropy.units as u
import numpy as np

# use Quantity(..., dtype=int) to define integer parameters
# (otherwise integers are converted to float by default)
FRIDA_NAXIS1_HAWAII = Quantity(value=2048, unit=u.pix, dtype=int)  # dispersion direction
FRIDA_NAXIS2_HAWAII = Quantity(value=2048, unit=u.pix, dtype=int)  # spatial direction (slices)
FRIDA_NAXIS1_HAWAII_FIRST_USEFUL_PIXEL = Quantity(
    value=5, unit=u.pix, dtype=int
)  # first useful pixel in the dispersion direction
FRIDA_NAXIS1_HAWAII_LAST_USEFUL_PIXEL = Quantity(
    value=2044, unit=u.pix, dtype=int
)  # last useful pixel in the dispersion direction
FRIDA_NAXIS2_HAWAII_FIRST_USEFUL_PIXEL = Quantity(
    value=5, unit=u.pix, dtype=int
)  # first useful pixel in the spatial direction
FRIDA_NAXIS2_HAWAII_LAST_USEFUL_PIXEL = Quantity(
    value=2044, unit=u.pix, dtype=int
)  # last useful pixel in the spatial direction

FRIDA_NSLICES = 30
# number of IFU pixels spanned by the width of each slice (along NAXIS1 of the IFU)
FRIDA_OVERSAMPLING_SLICE_WIDTH = 2

# IFU size perpendicular to the slices (the slice index increases along this axis;
# the location within the slice width shifts photons along the dispersion direction
# of the detector)
FRIDA_NAXIS1_IFU = Quantity(value=FRIDA_OVERSAMPLING_SLICE_WIDTH * FRIDA_NSLICES, unit=u.pix, dtype=int)
# IFU size along the slices (number of pixels along each slice)
FRIDA_NAXIS2_IFU = Quantity(value=64, unit=u.pix, dtype=int)

FRIDA_DEFAULT_WAVELENGTH_UNIT = u.m

FRIDA_VALID_GRATINGS = ["LOW-ZJ", "LOW-JH", "MEDIUM-Z", "MEDIUM-J", "MEDIUM-H", "MEDIUM-K", "HIGH-H", "HIGH-K"]

FRIDA_VALID_SPATIAL_SCALES = ["FINE", "MEDIUM", "COARSE"]

FRIDA_SPATIAL_SCALE = {
    "FINE": 0.01 * u.arcsec / u.pix,
    "MEDIUM": 0.02 * u.arcsec / u.pix,
    "COARSE": 0.04 * u.arcsec / u.pix,
}

# Define array for slice ID from index conversions
DEF_SLICEID_FROM_SLICEINDEX = np.array(
    [1, 30, 2, 29, 3, 28, 4, 27, 5, 26, 6, 25, 7, 24, 8, 23, 9, 22, 10, 21, 11, 20, 12, 19, 13, 18, 14, 17, 15, 16],
    dtype=int,
)  # slice ID from index (0-29)
if len(DEF_SLICEID_FROM_SLICEINDEX) != FRIDA_NSLICES:
    raise ValueError(
        f"Length of DEF_SLICEID_FROM_SLICEINDEX ({len(DEF_SLICEID_FROM_SLICEINDEX)}) "
        f"does not match FRIDA_NSLICES ({FRIDA_NSLICES})"
    )

# Define array for slice index from slice ID conversions
# (note: slice ID is 1-30, slice index is 0-29; the first element of the array
# is a dummy value for non-existent slice ID 0)
# The array is obtained by inverting DEF_SLICEID_FROM_SLICEINDEX directly
# (sliceid_from_sliceindex cannot be used here without a circular import)
DEF_SLICEINDEX_FROM_SLICEID = np.full(FRIDA_NSLICES + 1, -1, dtype=int)
DEF_SLICEINDEX_FROM_SLICEID[DEF_SLICEID_FROM_SLICEINDEX] = np.arange(FRIDA_NSLICES)
if len(DEF_SLICEINDEX_FROM_SLICEID) != FRIDA_NSLICES + 1:
    raise ValueError(
        f"Length of DEF_SLICEINDEX_FROM_SLICEID ({len(DEF_SLICEINDEX_FROM_SLICEID)}) "
        f"does not match FRIDA_NSLICES + 1 ({FRIDA_NSLICES + 1})"
    )
