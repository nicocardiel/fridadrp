#
# Copyright 2026 Universidad Complutense de Madrid
#
# This file is part of FRIDA DRP
#
# SPDX-License-Identifier: GPL-3.0-or-later
# License-Filename: LICENSE.txt
#

import numpy as np

from fridadrp.core.constants import FRIDA_NSLICES
from fridadrp.core.constants import DEF_SLICEID_FROM_SLICEINDEX


def sliceid_from_sliceindex(slice_index):
    """Convert slice index (0-29) to slice ID (1-30)

    Parameters
    ----------
    slice_index : int or array-like of int
        Slice index (0-29).

    Returns
    -------
    slice_id : int or array-like of int
        Slice ID (1-30).

    """
    if isinstance(slice_index, (int, np.integer)):
        if slice_index < 0 or slice_index >= FRIDA_NSLICES:
            raise ValueError(f"Slice index must be in the range [0, {FRIDA_NSLICES - 1}]")
        return DEF_SLICEID_FROM_SLICEINDEX[slice_index]
    elif isinstance(slice_index, (list, np.ndarray, range)):
        slice_index = np.asarray(slice_index)
        if np.any((slice_index < 0) | (slice_index >= FRIDA_NSLICES)):
            raise ValueError(f"Slice index must be in the range [0, {FRIDA_NSLICES - 1}]")
        return DEF_SLICEID_FROM_SLICEINDEX[slice_index]
    else:
        raise TypeError(f"slice_index of type {type(slice_index)} must be an int or array-like of int")


# Define array for slice index from slice ID conversions
# (note: slice ID is 1-30, slice index is 0-29; the first element of the array
# is a dummy value for non-existent slice ID 0)
# Make use of the sliceid_from_sliceindex function to generate the array
DEF_SLICEINDEX_FROM_SLICEID = np.full(FRIDA_NSLICES + 1, -1, dtype=int)
for i in range(FRIDA_NSLICES):
    slice_id = sliceid_from_sliceindex(i)
    DEF_SLICEINDEX_FROM_SLICEID[slice_id] = i
if len(DEF_SLICEINDEX_FROM_SLICEID) != FRIDA_NSLICES + 1:
    raise ValueError(
        f"Length of DEF_SLICEINDEX_FROM_SLICEID ({len(DEF_SLICEINDEX_FROM_SLICEID)}) "
        f"does not match FRIDA_NSLICES + 1 ({FRIDA_NSLICES + 1})"
    )
