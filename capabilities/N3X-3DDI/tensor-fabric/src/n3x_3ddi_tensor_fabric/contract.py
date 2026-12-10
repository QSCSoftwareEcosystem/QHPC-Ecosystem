"""Run the 20D tensor-fabric contract: 29 checks over 6 groups, matching
the sealed ``03_20D_COD3R/20D_CONTRACT_TEST.txt`` receipt byte-for-byte.

Exit 0 only if all checks pass. Prints one ``[OK]``/``[FAIL]`` line per check
and a final ``20D CONTRACT: n/29 checks passed`` line, so the output is a
verifiable receipt rather than a claim.
"""

from __future__ import annotations

import sys

from .fabric import (
    MAX_RANK,
    Arena,
    SpatialFrame,
    alloc_tensor_buffer,
    commit_spatial_frame,
    compute_strides_20d,
    resolve_offset_20d,
    set_dim_20d,
)

_checks: list[bool] = []


def _check(label: str, got, want) -> None:
    ok = got == want
    _checks.append(ok)
    print(f"  [{'OK' if ok else 'FAIL'}] {label}: got={got} want={want}")


def main() -> int:
    print("1. set_dim_20d bounds (20D max):")
    _check("set dim 0", set_dim_20d(20, 0, 0), 0)
    _check("set dim 19", set_dim_20d(20, 19, 0), 0)
    _check("reject dim 20", set_dim_20d(20, 20, 0), -1)

    print("2. compute_strides_20d vs independent reference:")
    cases = [
        [3, 4],
        [2, 3, 5],
        [2, 2, 2, 2],
        [2, 3, 2, 4, 5],
        [2, 2, 2, 2, 2, 2, 2, 3],
    ]
    for dims in cases:
        product, strides = compute_strides_20d(dims)
        ref_product = 1
        for d in dims:
            ref_product *= d
        ref_strides = [0] * len(dims)
        acc = 1
        for i in range(len(dims) - 1, -1, -1):
            ref_strides[i] = acc
            acc *= dims[i]
        _check(f"rank{len(dims)} dims={dims} product", product, ref_product)
        _check(f"rank{len(dims)} strides", strides, ref_strides)

    print("3. resolve_offset_20d linearization:")
    _check("coord[0, 0, 0] elem=1", resolve_offset_20d([3, 4, 5], [0, 0, 0]), 0)
    _check("coord[1, 2, 3] elem=1", resolve_offset_20d([3, 4, 5], [1, 2, 3]), 33)
    _check("coord[2, 3, 4] elem=1", resolve_offset_20d([3, 4, 5], [2, 3, 4]), 59)
    _check("coord[1, 0, 0] elem=1", resolve_offset_20d([3, 4, 5], [1, 0, 0]), 20)
    _check(
        "coord[1,2,3] elem=4 (fp32)",
        resolve_offset_20d([3, 4, 5], [1, 2, 3], elem_size=4),
        132,
    )

    print("4. alloc_tensor_buffer alignment:")
    arena = Arena(capacity=4096)
    a = alloc_tensor_buffer(arena, 32)
    _check("first alloc 64-aligned", a % 64, 0)
    b = alloc_tensor_buffer(arena, 32)
    _check("second alloc 64-aligned", b % 64, 0)
    _check("no overlap", not arena.overlaps(), True)
    c = alloc_tensor_buffer(arena, 32)
    _check("third alloc 64-aligned", c % 64, 0)
    _check("arena advanced", arena.cursor > 0, True)

    print("5. commit_spatial_frame -> host callback:")
    seen: list[SpatialFrame] = []

    def host(frame: SpatialFrame) -> None:
        seen.append(frame)

    frame = SpatialFrame(frame_id=42, ptr=4096, length=256)
    commit_spatial_frame(frame, host)
    _check("host notified once", len(seen), 1)
    _check("frame ptr", seen[0].ptr, 4096)
    _check("frame len", seen[0].length, 256)
    _check("frame id", seen[0].frame_id, 42)

    print("6. compute_strides_20d fail-closed:")
    _check("rank 0 -> 0", compute_strides_20d([])[0], 0)
    _check(
        "rank 21 -> 0",
        compute_strides_20d([2] * (MAX_RANK + 1))[0],
        0,
    )

    passed = sum(_checks)
    total = len(_checks)
    print(f"\n20D CONTRACT: {passed}/{total} checks passed")
    ok = passed == total == 29
    print(f"RESULT: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
