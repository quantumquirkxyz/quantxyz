"""Validate the maturity status contract across governance registries."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    work = yaml.safe_load((ROOT / "governance/work-items.yaml").read_text())
    gates = yaml.safe_load((ROOT / "governance/curriculum-gates.yaml").read_text())["gates"]
    evidence = yaml.safe_load((ROOT / "governance/evidence-registry.yaml").read_text())["records"]
    evidence_by_gate = {record["curriculum_gate"]: record for record in evidence}
    errors: list[str] = []
    for item in work["work_items"]:
        gate_id = item["curriculum_gate"]
        if gate_id not in gates or gate_id not in evidence_by_gate:
            continue
        work_status = item["status"]
        gate_status = gates[gate_id]["status"]
        evidence_status = evidence_by_gate[gate_id]["status"]
        if gate_status != evidence_status:
            errors.append(f"{gate_id}: gate and evidence statuses differ")
        if work_status in {"validated", "promoted"} and work_status != gate_status:
            errors.append(
                f"{item['id']}: implementation status {work_status!r} overstates gate {gate_status!r}"
            )
    if errors:
        print("\n".join(errors))
        return 1
    print("governance registries are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
