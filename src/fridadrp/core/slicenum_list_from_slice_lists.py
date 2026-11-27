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
from fridadrp.core.sliceindex_from_sliceid import sliceindex_from_sliceid


def slicenum_list_from_slice_lists(slicenum_list, sliceid_list):
    """Return a list of slice numbers from the provided slicenum_list and sliceid_list

    This function facilitates the selection of slices to process based
    on either slice numbers or slice IDs. It checks for valid input and ensures
    that the provided lists are compatible. If both lists are provided, an error is raised.

    Parameters
    ----------
    slicenum_list : list of int
        List of slice numbers (1-30) to process. Use [0] to indicate all slices.
    sliceid_list : list of int
        List of slice IDs (1-30) to process. Use [0] to indicate all slices.

    Returns
    -------
    slicenum_to_process : list of int
        List of slice numbers to process.

    Raises
    ------
    TypeError
        If either `slicenum_list` or `sliceid_list` is not a list.
        If any element in `slicenum_list` or `sliceid_list` is not an integer
        or is a boolean.
    ValueError
        If either `slicenum_list` or `sliceid_list` is empty, contains
        duplicated or out-of-range values, contains 0 together with other
        values, or if both lists are provided simultaneously.

    Notes
    -----
    Slices are identified in two different ways:

    - Slice number (1-30): position of the slice in the detector,
      i.e. slice index (0-29) + 1, following the order in which the
      slices appear along the spatial direction of the HAWAII detector.
    - Slice ID (1-30): physical identifier of the slice in the IFU,
      given by `DEF_SLICEID_FROM_SLICEINDEX`.

    The two numberings do not coincide. For example, slice number 2
    (slice index 1) corresponds to slice ID 30.

    """

    # Check that the input lists are valid
    if not isinstance(slicenum_list, list):
        raise TypeError(f"slicenum_list must be a list, but is of type {type(slicenum_list)}")
    if not isinstance(sliceid_list, list):
        raise TypeError(f"sliceid_list must be a list, but is of type {type(sliceid_list)}")

    # Check that the input lists are not empty
    if len(slicenum_list) == 0:
        raise ValueError("slicenum_list cannot be empty")
    if len(sliceid_list) == 0:
        raise ValueError("sliceid_list cannot be empty")

    # Check that the input lists contain valid slice numbers and slice IDs
    for slicenum in slicenum_list:
        if not isinstance(slicenum, (int, np.integer)) or isinstance(slicenum, bool):
            raise TypeError(f"Each element of slicenum_list must be an int, but found {type(slicenum)}")
        if slicenum < 0 or slicenum > FRIDA_NSLICES:
            raise ValueError(f"Slice number {slicenum} in slicenum_list is out of range [0, {FRIDA_NSLICES}]")
    for sliceid in sliceid_list:
        if not isinstance(sliceid, (int, np.integer)) or isinstance(sliceid, bool):
            raise TypeError(f"Each element of sliceid_list must be an int, but found {type(sliceid)}")
        if sliceid < 0 or sliceid > FRIDA_NSLICES:
            raise ValueError(f"Slice ID {sliceid} in sliceid_list is out of range [0, {FRIDA_NSLICES}]")

    # Check that the input lists do not contain duplicates
    if len(slicenum_list) != len(set(slicenum_list)):
        raise ValueError("slicenum_list contains duplicate values")
    if len(sliceid_list) != len(set(sliceid_list)):
        raise ValueError("sliceid_list contains duplicate values")

    # Avoid incompatible choices of slicenum and sliceid
    if slicenum_list != [0] and sliceid_list != [0]:
        raise ValueError("Cannot specify both slicenum_list and sliceid_list. Please choose one.")
    if slicenum_list != [0] and 0 in slicenum_list:
        raise ValueError("Invalid value in slicenum_list: 0. Use 0 only to indicate all slices.")
    if sliceid_list != [0] and 0 in sliceid_list:
        raise ValueError("Invalid value in sliceid_list: 0. Use 0 only to indicate all slices.")
    if sliceid_list == [0]:
        # Convert np.int64 to int (and return a copy of the list)
        slicenum_to_process = [int(i) for i in slicenum_list]
    else:
        slicenum_to_process = [int(sliceindex_from_sliceid(i) + 1) for i in sliceid_list]
    if slicenum_to_process == [0]:
        slicenum_to_process = list(range(1, FRIDA_NSLICES + 1))  # All slices

    # Return the list of slice numbers to process
    return slicenum_to_process
