"""Validate the maturity status contract across governance registries."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    work = yaml.safe_load((ROOT / "governance/work-items.yaml").read_text())
    gate_doc = yaml.safe_load((ROOT / "governance/curriculum-gates.yaml").read_text())
    evidence = yaml.safe_load((ROOT / "governance/evidence-registry.yaml").read_text())["records"]
    gates = gate_doc["gates"]
    allowed = set(work["lifecycle_states"])
    errors: list[str] = []
    if len({item["id"] for item in work["work_items"]}) != len(work["work_items"]):
        errors.append("work-items.yaml contains duplicate item identifiers")
    evidence_ids = [record.get("curriculum_gate") for record in evidence]
    if len(set(evidence_ids)) != len(evidence_ids):
        errors.append("evidence-registry.yaml contains duplicate curriculum gates")
    if set(gates) != {f"C{i}" for i in range(9)}:
        errors.append("curriculum-gates.yaml must declare exactly C0 through C8")
    for gate_id, gate in gates.items():
        status = gate.get("status")
        if status not in allowed:
            errors.append(f"{gate_id}: invalid status {status!r}")
        for relative in gate.get("evidence", []):
            if not (ROOT / relative).exists():
                errors.append(f"{gate_id}: missing evidence path {relative}")
        if status == "promoted" and gate.get("blockers"):
            errors.append(f"{gate_id}: promoted gate cannot retain blockers")
    evidence_by_gate: dict[str, dict] = {}
    for record in evidence:
        gate_id = record.get("curriculum_gate")
        if gate_id not in gates:
            errors.append(f"evidence registry references unknown gate {gate_id!r}")
            continue
        evidence_by_gate[gate_id] = record
        if record.get("status") not in allowed:
            errors.append(f"{gate_id}: evidence has invalid status {record.get('status')!r}")
        for relative in record.get("artifacts", []):
            if not (ROOT / relative).exists():
                errors.append(f"{gate_id}: missing artifact path {relative}")
    for item in work["work_items"]:
        gate_id = item["curriculum_gate"]
        if gate_id == "C0-C8":
            if item["status"] not in allowed:
                errors.append(f"{item['id']}: invalid status {item['status']!r}")
            continue
        if gate_id not in gates:
            errors.append(f"{item['id']}: unknown curriculum gate {gate_id!r}")
            continue
        if gate_id not in evidence_by_gate:
            errors.append(f"{item['id']}: missing evidence record for {gate_id}")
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
