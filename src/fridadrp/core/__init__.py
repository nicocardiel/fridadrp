#
# Copyright 2026 Universidad Complutense de Madrid
#
# This file is part of FRIDA DRP
#
# SPDX-License-Identifier: GPL-3.0-or-later
# License-Filename: LICENSE.txt
#

"""Core constants and slice-numbering utilities of FRIDA DRP.

The constants are defined in `fridadrp.core.constants` and the functions
in individual submodules; all of them are re-exported here so that they
can be imported directly from `fridadrp.core`.
"""

from fridadrp.core.constants import FRIDA_NAXIS1_HAWAII
from fridadrp.core.constants import FRIDA_NAXIS2_HAWAII
from fridadrp.core.constants import FRIDA_NAXIS1_HAWAII_FIRST_USEFUL_PIXEL
from fridadrp.core.constants import FRIDA_NAXIS1_HAWAII_LAST_USEFUL_PIXEL
from fridadrp.core.constants import FRIDA_NAXIS2_HAWAII_FIRST_USEFUL_PIXEL
from fridadrp.core.constants import FRIDA_NAXIS2_HAWAII_LAST_USEFUL_PIXEL
from fridadrp.core.constants import FRIDA_NAXIS1_IFU
from fridadrp.core.constants import FRIDA_NAXIS2_IFU
from fridadrp.core.constants import FRIDA_OVERSAMPLING_SLICE_WIDTH
from fridadrp.core.constants import FRIDA_NSLICES
from fridadrp.core.constants import FRIDA_DEFAULT_WAVELENGTH_UNIT
from fridadrp.core.constants import FRIDA_VALID_GRATINGS
from fridadrp.core.constants import FRIDA_VALID_SPATIAL_SCALES
from fridadrp.core.constants import FRIDA_SPATIAL_SCALE
from fridadrp.core.constants import DEF_SLICEID_FROM_SLICEINDEX
from fridadrp.core.constants import DEF_SLICEINDEX_FROM_SLICEID

from fridadrp.core.set_hawaii_border_pixels_to_nan import set_hawaii_border_pixels_to_nan
from fridadrp.core.sliceid_from_sliceindex import sliceid_from_sliceindex
from fridadrp.core.sliceindex_from_sliceid import sliceindex_from_sliceid
from fridadrp.core.slicenum_list_from_slice_lists import slicenum_list_from_slice_lists

__all__ = [
    "FRIDA_NAXIS1_HAWAII",
    "FRIDA_NAXIS2_HAWAII",
    "FRIDA_NAXIS1_HAWAII_FIRST_USEFUL_PIXEL",
    "FRIDA_NAXIS1_HAWAII_LAST_USEFUL_PIXEL",
    "FRIDA_NAXIS2_HAWAII_FIRST_USEFUL_PIXEL",
    "FRIDA_NAXIS2_HAWAII_LAST_USEFUL_PIXEL",
    "FRIDA_NAXIS1_IFU",
    "FRIDA_NAXIS2_IFU",
    "FRIDA_NSLICES",
    "FRIDA_OVERSAMPLING_SLICE_WIDTH",
    "FRIDA_DEFAULT_WAVELENGTH_UNIT",
    "FRIDA_VALID_GRATINGS",
    "FRIDA_VALID_SPATIAL_SCALES",
    "FRIDA_SPATIAL_SCALE",
    "DEF_SLICEID_FROM_SLICEINDEX",
    "DEF_SLICEINDEX_FROM_SLICEID",
    "set_hawaii_border_pixels_to_nan",
    "sliceid_from_sliceindex",
    "sliceindex_from_sliceid",
    "slicenum_list_from_slice_lists",
]
