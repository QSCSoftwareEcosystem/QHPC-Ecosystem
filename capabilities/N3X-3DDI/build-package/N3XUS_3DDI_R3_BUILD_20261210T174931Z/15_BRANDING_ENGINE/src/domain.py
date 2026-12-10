"""N3X:3DDI canonical domain model.

20D-first: every asset carries an optional 20D tensor binding (rank<=20, dims)
that is validated by the real N3X:COD3R engine (see r3_bind_20d.py). Geometry,
scenes and media are adapters that reference canonical asset IDs; they never
replace the canonical record.

Stdlib only. Integer minor units for all money. Explicit units on every field.
"""
from __future__ import annotations

import json
import hashlib
import time
from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Optional


# ---------- enums (typed status, no free strings) ----------

class TwinMaturity(str, Enum):
    DESIGN_MODEL = "DESIGN_MODEL"
    SIMULATED_MODEL = "SIMULATED_MODEL"
    CONNECTED_READ_ONLY_TWIN = "CONNECTED_READ_ONLY_TWIN"
    CONTROLLED_OPERATIONAL_TWIN = "CONTROLLED_OPERATIONAL_TWIN"


class SubstitutionClass(str, Enum):
    VIRTUAL_REPLACEABLE = "VIRTUAL_REPLACEABLE"
    SOFTWARE_SUBSTITUTE = "SOFTWARE_SUBSTITUTE"
    SHARED_COMPUTE = "SHARED_COMPUTE"
    REMOTE_SHARED_CAPTURE = "REMOTE_SHARED_CAPTURE"
    USER_OWNED_DEVICE = "USER_OWNED_DEVICE"
    RENTAL_OR_PROCUREMENT = "RENTAL_OR_PROCUREMENT"
    PHYSICAL_CAPTURE_REQUIRED = "PHYSICAL_CAPTURE_REQUIRED"


class EvidenceClass(str, Enum):
    MANUFACTURER_FACT = "MANUFACTURER_FACT"
    OWNER_SOURCE = "OWNER_SOURCE"
    MEASURED = "MEASURED"
    SIMULATION = "SIMULATION"
    INFERENCE = "INFERENCE"
    PLACEHOLDER = "PLACEHOLDER"
    NOT_VERIFIED = "NOT_VERIFIED"


class CaptureMode(str, Enum):
    SYNTHETIC_ONLY = "SYNTHETIC_ONLY"
    VIRTUAL_PRODUCTION = "VIRTUAL_PRODUCTION"
    HYBRID_CAPTURE = "HYBRID_CAPTURE"
    REMOTE_CAPTURE = "REMOTE_CAPTURE"
    PHYSICAL_STUDIO_REQUIRED = "PHYSICAL_STUDIO_REQUIRED"


# ---------- 20D binding ----------

@dataclass
class Tensor20D:
    """A canonical 20D binding. rank 1..20; dims positive; validated by engine."""
    rank: int
    dims: list[int]
    elem_bytes: int = 4

    def validate(self) -> None:
        if not (1 <= self.rank <= 20):
            raise ValueError(f"20D rank must be 1..20, got {self.rank}")
        if len(self.dims) != self.rank:
            raise ValueError(f"dims length {len(self.dims)} != rank {self.rank}")
        for d in self.dims:
            if not isinstance(d, int) or d <= 0:
                raise ValueError(f"dim must be positive int, got {d!r}")
        if self.elem_bytes not in (1, 2, 4, 8):
            raise ValueError("elem_bytes must be 1/2/4/8")

    @property
    def element_count(self) -> int:
        n = 1
        for d in self.dims:
            n *= d
        return n

    @property
    def byte_size(self) -> int:
        return self.element_count * self.elem_bytes


# ---------- asset / capability ----------

@dataclass
class Asset:
    asset_id: str
    name: str
    category: str                      # camera, switcher, workstation, cnc, ...
    evidence_class: EvidenceClass
    substitution_class: SubstitutionClass
    twin_maturity: TwinMaturity = TwinMaturity.DESIGN_MODEL
    tensor20d: Optional[Tensor20D] = None
    source_ref: str = ""               # path/URL of the source evidence
    source_sha256: str = ""
    units: dict = field(default_factory=dict)   # explicit unit system per field
    specs: dict = field(default_factory=dict)
    created_utc: float = field(default_factory=time.time)

    def validate(self) -> None:
        if not self.asset_id:
            raise ValueError("asset_id required")
        if self.tensor20d is not None:
            self.tensor20d.validate()
        if self.source_sha256 and len(self.source_sha256) != 64:
            raise ValueError("source_sha256 must be 64 hex chars")


@dataclass
class Capability:
    """A device/function capability and how it is satisfied virtually."""
    capability_id: str
    asset_id: str
    function: str
    substitution_class: SubstitutionClass
    fidelity_note: str = ""            # what is lost vs the physical device
    residual_physical_need: str = ""   # what still needs real-world input


# ---------- constraints ----------

@dataclass
class Constraint:
    constraint_id: str
    kind: str            # signal, timing, bandwidth, compute, power, thermal, storage, rights
    subject_ids: list[str]
    rule: str
    units: dict = field(default_factory=dict)


@dataclass
class ConstraintResult:
    constraint_id: str
    satisfied: bool
    detail: str


# ---------- production workflow ----------

@dataclass
class ProductionWorkflow:
    workflow_id: str
    name: str
    asset_ids: list[str]
    capture_mode: CaptureMode
    steps: list[str] = field(default_factory=list)


# ---------- master / micro build ----------

@dataclass
class MasterBuild:
    master_id: str
    version: str
    asset_ids: list[str]
    workflow_ids: list[str]
    cod3r_20d_contract_sha256: str     # pins the 20D engine it binds to
    created_utc: float = field(default_factory=time.time)

    def pin_hash(self) -> str:
        blob = json.dumps({
            "master_id": self.master_id, "version": self.version,
            "asset_ids": sorted(self.asset_ids),
            "workflow_ids": sorted(self.workflow_ids),
            "cod3r_20d_contract_sha256": self.cod3r_20d_contract_sha256,
        }, sort_keys=True).encode()
        return hashlib.sha256(blob).hexdigest()


@dataclass
class MicroBuild:
    micro_id: str
    tenant_id: str
    master_id: str
    master_pin: str                     # must equal MasterBuild.pin_hash()
    profile: str                        # solo_creator | podcaster | indie_filmmaker
    permitted_capability_ids: list[str]
    quota_gpu_seconds: int = 0
    quota_storage_gb_month: int = 0
    capture_mode: CaptureMode = CaptureMode.SYNTHETIC_ONLY
    created_utc: float = field(default_factory=time.time)

    def validate(self, master: MasterBuild) -> None:
        if self.master_id != master.master_id:
            raise ValueError("micro references wrong master")
        if self.master_pin != master.pin_hash():
            raise ValueError("micro master_pin does not match master (drift)")


# ---------- evidence / economics ----------

@dataclass
class EvidenceRecord:
    evidence_id: str
    subject_id: str
    evidence_class: EvidenceClass
    description: str
    sha256: str = ""
    timestamp_utc: float = field(default_factory=time.time)


@dataclass
class Quote:
    """Integer minor units only. Never float."""
    quote_id: str
    micro_id: str
    currency: str
    one_time_minor_units: int
    recurring_software_license_minor_units: int = 0   # always 0 per policy
    notes: str = ""


@dataclass
class RevenueEvent:
    """80/20 split in integer cents. Eligible-receipts only."""
    event_id: str
    micro_id: str
    gross_minor_units: int
    deductions_minor_units: int
    policy_version: str = "80-20-v1"

    @property
    def distributable(self) -> int:
        return max(0, self.gross_minor_units - self.deductions_minor_units)

    def split(self) -> tuple[int, int]:
        """Return (creator, platform). Creator gets 80% via integer //,
        platform gets the remainder so the two always reconstitute the total."""
        creator = (self.distributable * 80) // 100
        platform = self.distributable - creator
        return creator, platform


@dataclass
class AuditEvent:
    seq: int
    at_utc: float
    kind: str
    subject_id: str
    detail: str
    prev_hash: str = ""
    this_hash: str = ""


def to_json(obj) -> str:
    def enc(o):
        if isinstance(o, Enum):
            return o.value
        if isinstance(o, Tensor20D):
            return asdict(o)
        raise TypeError(f"not serializable: {type(o)}")
    return json.dumps(asdict(obj), default=enc, sort_keys=True, indent=2)
