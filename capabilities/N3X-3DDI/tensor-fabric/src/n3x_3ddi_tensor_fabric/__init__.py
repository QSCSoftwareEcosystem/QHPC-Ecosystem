"""N3X:3DDI 20D tensor fabric — deterministic bind layer.

Reconstruction of the 20D tensor-fabric surface described by the N3X:3DDI R3
build (``03_20D_COD3R/20D_CONTRACT_TEST.txt``). The fabric exposes a rank-<=20
shape algebra (dimension bounds, row-major strides, linear offset resolution),
a 64-byte-aligned tensor arena, and a commit path that hands a finished spatial
frame to a host callback. It performs no inference; every result is a pure
function of its inputs.
"""

from .fabric import (
    MAX_RANK,
    Arena,
    SpatialFrame,
    alloc_tensor_buffer,
    build_spatial_frame_artifact,
    commit_spatial_frame,
    compute_strides_20d,
    resolve_offset_20d,
    set_dim_20d,
)

__all__ = [
    "MAX_RANK",
    "Arena",
    "SpatialFrame",
    "alloc_tensor_buffer",
    "build_spatial_frame_artifact",
    "commit_spatial_frame",
    "compute_strides_20d",
    "resolve_offset_20d",
    "set_dim_20d",
]

__version__ = "1.0.0"
