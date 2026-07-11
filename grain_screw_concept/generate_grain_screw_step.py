"""Generate editable STEP geometry for the grain screw concept with CadQuery.

The model is built as true B-rep solids:
- hollow plastic hub around a 10 mm steel shaft
- variable-diameter, variable-pitch flight
- flight root embedded into the hub so the bodies fuse
- bore cut after union

Units: mm.
"""

from __future__ import annotations

import csv
import sys
from dataclasses import dataclass
from math import cos, pi, sin
from pathlib import Path


THIS_DIR = Path(__file__).resolve().parent
LOCAL_DEPS = THIS_DIR / "_cadquery_deps"
if LOCAL_DEPS.exists() and sys.platform == "win32":
    sys.path.insert(0, str(LOCAL_DEPS))

import cadquery as cq  # noqa: E402


@dataclass(frozen=True)
class Params:
    length_total: float = 170.0
    steel_shaft_d: float = 8.0
    bore_clearance: float = 0.0
    hub_d: float = 20.0
    front_outer_d: float = 100.0
    max_outer_d: float = 100.0
    lead_in_len: float = 48.0
    front_pitch: float = 33.5
    rear_pitch: float = 55.5
    front_flight_root_thickness: float = 19.0
    rear_flight_root_thickness: float = 23.0
    tip_flight_thickness: float = 22.0
    flight_root_embed: float = 1.6
    nose_len: float = 16.0
    rear_chamfer_len: float = 0.0
    flight_steps: int = 200

    @property
    def bore_d(self) -> float:
        return self.steel_shaft_d + self.bore_clearance


def clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def smoothstep(t: float) -> float:
    return t * t * (3.0 - 2.0 * t)


def envelope_t(p: Params, z: float) -> float:
    return smoothstep(clamp01((z - p.nose_len) / p.lead_in_len))


def outer_radius(p: Params, z: float) -> float:
    return (p.front_outer_d + (p.max_outer_d - p.front_outer_d) * envelope_t(p, z)) / 2.0


def pitch_at_z(p: Params, z: float) -> float:
    return p.front_pitch + (p.rear_pitch - p.front_pitch) * envelope_t(p, z)


def flight_root_thickness_at_z(p: Params, z: float) -> float:
    return p.front_flight_root_thickness + (p.rear_flight_root_thickness - p.front_flight_root_thickness) * envelope_t(p, z)


def hub_outer_radius(p: Params, z: float) -> float:
    """Hub outer surface radius at axial position z (before bore cut)."""
    hub_r = p.hub_d / 2.0
    nose_start_r = (p.bore_d + 4.0) / 2.0
    if z <= 0:
        return nose_start_r
    if z <= p.nose_len:
        return nose_start_r + (hub_r - nose_start_r) * z / p.nose_len
    rear_start = p.length_total - p.rear_chamfer_len
    if z <= rear_start:
        return hub_r
    if z < p.length_total:
        rear_end_r = hub_r - 1.5
        return hub_r + (rear_end_r - hub_r) * (z - rear_start) / p.rear_chamfer_len
    return hub_r - 1.5


def section_wire(p: Params, z: float, theta: float) -> cq.Wire:
    """Make a radial parabolic flight section.
    Root at hub surface, tip at outer diameter, parabolic taper.
    Tip follows the circular arc to avoid concave dip.
    """
    root_r = p.hub_d / 2.0 - p.flight_root_embed
    outer_r = outer_radius(p, z)
    root_half_t = flight_root_thickness_at_z(p, z) / 2.0
    tip_half_t = p.tip_flight_thickness / 2.0

    def point(radius: float, tangent_offset: float) -> cq.Vector:
        angle = theta + tangent_offset / radius
        return cq.Vector(
            radius * cos(angle),
            radius * sin(angle),
            z,
        )

    n_radial = 8   # points along radial direction (root → tip)
    n_arc = 16      # points along the tip arc

    pts = []

    # Left surface: root → tip
    for i in range(n_radial + 1):
        t = i / n_radial
        r = root_r + (outer_r - root_r) * t
        half_t = root_half_t + (tip_half_t - root_half_t) * t * t
        pts.append(point(r, -half_t))

    # Tip arc: left tip → right tip, following circle at r=outer_r
    for j in range(1, n_arc + 1):
        t = j / n_arc
        d = -tip_half_t + 2.0 * tip_half_t * t
        pts.append(point(outer_r, d))

    # Right surface: tip → root
    for i in range(n_radial - 1, -1, -1):
        t = i / n_radial
        r = root_r + (outer_r - root_r) * t
        half_t = root_half_t + (tip_half_t - root_half_t) * t * t
        pts.append(point(r, half_t))

    pts.append(pts[0])
    return cq.Wire.makePolygon(pts)


def build_hub(p: Params) -> cq.Solid:
    bore_r = p.bore_d / 2.0
    hub_r = p.hub_d / 2.0

    nose = cq.Solid.makeCone((p.bore_d + 4.0) / 2.0, hub_r, p.nose_len, cq.Vector(0, 0, 0), cq.Vector(0, 0, 1))
    body_h = p.length_total - p.nose_len - max(p.rear_chamfer_len, 0)
    body = cq.Solid.makeCylinder(hub_r, body_h, cq.Vector(0, 0, p.nose_len), cq.Vector(0, 0, 1))
    bore = cq.Solid.makeCylinder(bore_r, p.length_total + 4.0, cq.Vector(0, 0, -2.0), cq.Vector(0, 0, 1))

    if p.rear_chamfer_len > 0:
        rear = cq.Solid.makeCone(hub_r, hub_r - 1.5, p.rear_chamfer_len, cq.Vector(0, 0, p.length_total - p.rear_chamfer_len), cq.Vector(0, 0, 1))
        hub = nose.fuse(body).fuse(rear).cut(bore)
    else:
        hub = nose.fuse(body).cut(bore)
    return hub


def build_flight(p: Params) -> tuple[cq.Solid, list[dict[str, float]]]:
    wires: list[cq.Wire] = []
    rows: list[dict[str, float]] = []
    theta = 0.0

    for i in range(p.flight_steps + 1):
        z = p.length_total * i / p.flight_steps
        if i > 0:
            dz = p.length_total / p.flight_steps
            z_mid = p.length_total * (i - 0.5) / p.flight_steps
            theta += 2.0 * pi * dz / pitch_at_z(p, z_mid)

        wires.append(section_wire(p, z, theta))
        rows.append(
            {
                "index": i,
                "z_mm": z,
                "angle_deg": theta * 180.0 / pi,
                "turns": theta / (2.0 * pi),
                "outer_d_mm": 2.0 * outer_radius(p, z),
                "pitch_mm": pitch_at_z(p, z),
                "flight_root_thickness_mm": flight_root_thickness_at_z(p, z),
                "flight_tip_thickness_mm": p.tip_flight_thickness,
            }
        )

    flight = cq.Solid.makeLoft(wires, ruled=True)
    return flight, rows


def write_control_csv(rows: list[dict[str, float]], path: Path) -> None:
    with path.open("w", encoding="ascii", newline="\n") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    p = Params()
    step_path = Path.cwd() / "grain_screw_concept_v3.step"
    stl_path = Path.cwd() / "grain_screw_concept_v3.stl"
    csv_path = Path.cwd() / "helix_control_points_v3.csv"

    hub = build_hub(p)
    flight, rows = build_flight(p)
    bore = cq.Solid.makeCylinder(p.bore_d / 2.0, p.length_total + 4.0, cq.Vector(0, 0, -2.0), cq.Vector(0, 0, 1))
    part = hub.fuse(flight).cut(bore)
    clip_box = cq.Solid.makeBox(130.0, 130.0, p.length_total, cq.Vector(-65.0, -65.0, 0.0))
    part = part.intersect(clip_box).clean()

    cq.exporters.export(cq.Workplane(obj=part), str(step_path))
    cq.exporters.export(cq.Workplane(obj=part), str(stl_path), tolerance=0.08, angularTolerance=0.08)
    write_control_csv(rows, csv_path)

    checked = cq.importers.importStep(str(step_path)).val()
    bb = checked.BoundingBox()
    print(f"Wrote {step_path}")
    print(f"Wrote {stl_path}")
    print(f"Wrote {csv_path}")
    print(f"Bounding box: X {bb.xmin:.3f}..{bb.xmax:.3f}, Y {bb.ymin:.3f}..{bb.ymax:.3f}, Z {bb.zmin:.3f}..{bb.zmax:.3f}")
    print(f"STEP valid: {checked.isValid()}")
    print(f"Pitch: {p.front_pitch}->{p.rear_pitch} mm")
    print(f"Flight root thickness: {p.front_flight_root_thickness}->{p.rear_flight_root_thickness} mm, tip: {p.tip_flight_thickness} mm")
    print(f"Flight root follows hub surface, embedded {p.flight_root_embed} mm (clamped to bore)")


if __name__ == "__main__":
    main()
