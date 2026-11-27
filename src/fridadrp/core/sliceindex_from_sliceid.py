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
from fridadrp.core.constants import DEF_SLICEINDEX_FROM_SLICEID


def sliceindex_from_sliceid(slice_id):
    """Convert slice ID (1-30) to slice index (0-29)

    Parameters
    ----------
    slice_id : int or array-like of int
        Slice ID (1-30).

    Returns
    -------
    slice_index : int or array-like of int
        Slice index (0-29).

    """
    if isinstance(slice_id, (int, np.integer)):
        if slice_id < 1 or slice_id > FRIDA_NSLICES:
            raise ValueError(f"Slice ID must be in the range [1, {FRIDA_NSLICES}]")
        return DEF_SLICEINDEX_FROM_SLICEID[slice_id]
    elif isinstance(slice_id, (list, np.ndarray, range)):
        slice_id = np.asarray(slice_id)
        if np.any((slice_id < 1) | (slice_id > FRIDA_NSLICES)):
            raise ValueError(f"Slice ID must be in the range [1, {FRIDA_NSLICES}]")
        return DEF_SLICEINDEX_FROM_SLICEID[slice_id]
    else:
        raise TypeError(f"slice_id of type {type(slice_id)} must be an int or array-like of int")
