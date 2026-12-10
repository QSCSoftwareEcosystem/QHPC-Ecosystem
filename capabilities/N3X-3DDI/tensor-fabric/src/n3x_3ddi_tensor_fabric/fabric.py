"""20D tensor-fabric algebra: bounds, row-major strides, offsets, arena, commit.

Pure functions and small stateful objects. No inference, no I/O beyond the
host callback supplied to ``commit_spatial_frame``.
"""

from __future__ import annotations

from dataclasses import dataclass, field

MAX_RANK = 20
ALIGNMENT = 64


def set_dim_20d(rank: int, index: int, value: int) -> int:
    """Return ``value`` if ``index`` is a valid dimension for ``rank``, else -1.

    A rank must be in ``1..MAX_RANK`` and ``0 <= index < rank``. Out-of-range
    requests fail closed with -1 rather than raising, matching the fabric ABI.
    """
    if rank < 1 or rank > MAX_RANK:
        return -1
    if index < 0 or index >= rank:
        return -1
    return value


def compute_strides_20d(dims: list[int]) -> tuple[int, list[int]]:
    """Return ``(product, strides)`` for a row-major layout of ``dims``.

    Fails closed on an empty shape, a rank above ``MAX_RANK``, or a non-positive
    dimension: returns ``(0, [])``.
    """
    if not dims or len(dims) > MAX_RANK:
        return 0, []
    if any(d <= 0 for d in dims):
        return 0, []
    product = 1
    for d in dims:
        product *= d
    strides = [0] * len(dims)
    acc = 1
    for i in range(len(dims) - 1, -1, -1):
        strides[i] = acc
        acc *= dims[i]
    return product, strides


def resolve_offset_20d(
    dims: list[int], coord: list[int], elem_size: int = 1
) -> int:
    """Linearise ``coord`` under row-major strides of ``dims`` in elements*bytes.

    Raises ``ValueError`` when the rank of ``coord`` does not match ``dims`` or a
    coordinate falls outside its dimension.
    """
    if len(coord) != len(dims):
        raise ValueError("coordinate rank does not match shape rank")
    product, strides = compute_strides_20d(dims)
    if product == 0:
        raise ValueError("invalid shape")
    offset = 0
    for i, c in enumerate(coord):
        if c < 0 or c >= dims[i]:
            raise ValueError(f"coordinate {c} out of range for dimension {dims[i]}")
        offset += c * strides[i]
    return offset * elem_size


@dataclass
class Arena:
    """A byte arena that hands out 64-byte-aligned, non-overlapping regions."""

    capacity: int = 1 << 20
    _cursor: int = 0
    _blocks: list[tuple[int, int]] = field(default_factory=list)

    def _align(self, n: int) -> int:
        return (n + (ALIGNMENT - 1)) // ALIGNMENT * ALIGNMENT

    def alloc(self, size: int) -> int:
        start = self._align(self._cursor)
        end = start + size
        if end > self.capacity:
            raise MemoryError("arena exhausted")
        self._blocks.append((start, end))
        self._cursor = end
        return start

    @property
    def cursor(self) -> int:
        return self._cursor

    def overlaps(self) -> bool:
        ordered = sorted(self._blocks)
        return any(
            ordered[i][1] > ordered[i + 1][0] for i in range(len(ordered) - 1)
        )


def alloc_tensor_buffer(arena: Arena, size: int) -> int:
    """Allocate ``size`` bytes from ``arena``; the returned offset is 64-aligned."""
    return arena.alloc(size)


@dataclass
class SpatialFrame:
    frame_id: int
    ptr: int
    length: int


def commit_spatial_frame(
    frame: SpatialFrame, host_callback
) -> SpatialFrame:
    """Hand ``frame`` to ``host_callback`` exactly once and return it."""
    host_callback(frame)
    return frame


def build_spatial_frame_artifact(
    frame_id: int, dims: list[int], payload: bytes
) -> dict:
    """Build an artifact conforming to ``n3x.spatial-frame@1``.

    The frame reports its own rank, dims, element count, byte size and the
    sha256 of ``payload``, so the emitted document validates against the
    published artifact-type schema without any out-of-band information.
    """
    import hashlib

    product, _ = compute_strides_20d(dims)
    if product == 0:
        raise ValueError("invalid shape for spatial frame")
    return {
        "frame_id": frame_id,
        "rank": len(dims),
        "dims": list(dims),
        "element_count": product,
        "byte_size": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
    }
