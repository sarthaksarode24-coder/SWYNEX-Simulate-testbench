#!/usr/bin/env python3
"""
Independent 4-state reference-model validation for digital_controller.v.

This script checks the supplied 16 practice vectors plus two explicitly
synthetic edge cases. It is not an HDL simulator. Run the Verilog testbench
in Vivado or another HDL simulator for the actual RTL simulation.
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
PRACTICE = ROOT / "data" / "original" / "practice-data.csv"
EDGE = ROOT / "data" / "working" / "synthetic-edge-cases.csv"
OUT = ROOT / "results" / "reference-model-validation.csv"
LOG = ROOT / "results" / "reference-model-validation.log"

def logic_not(value):
    if value == "0":
        return "1"
    if value == "1":
        return "0"
    return "x"  # X and Z both become unknown under bitwise NOT.

def logic_and(*values):
    # Verilog 4-state bitwise AND: any 0 dominates; all 1 gives 1;
    # otherwise the result is X.
    normalized = ["x" if v == "z" else v for v in values]
    if "0" in normalized:
        return "0"
    if all(v == "1" for v in normalized):
        return "1"
    return "x"

def dut_model(reset, enable, input_a, input_b):
    return logic_and(logic_not(reset), enable, input_a, input_b)

rows = []
with PRACTICE.open(newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        values = [row[k] for k in ("reset", "enable", "input_a", "input_b")]
        observed = dut_model(*values)
        expected = row["expected_output"].strip().lower()
        rows.append({
            "case_id": row["case_id"],
            "reset": row["reset"],
            "enable": row["enable"],
            "input_a": row["input_a"],
            "input_b": row["input_b"],
            "expected_output": expected,
            "observed_output": observed,
            "pass_fail": "PASS" if observed == expected else "FAIL",
            "evidence": "reference-model check of supplied practice vector"
        })

with EDGE.open(newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        values = [row[k].strip().lower() for k in ("reset", "enable", "input_a", "input_b")]
        # A blank CSV field is retained as blank in the source file and mapped
        # to Z only at the simulation boundary to represent a floating input.
        values = ["z" if v == "" else v for v in values]
        expected = row["expected_output"].strip().lower()
        observed = dut_model(*values)
        rows.append({
            "case_id": row["case_id"],
            "reset": values[0],
            "enable": values[1],
            "input_a": values[2],
            "input_b": values[3],
            "expected_output": expected,
            "observed_output": observed,
            "pass_fail": "PASS" if observed == expected else "FAIL",
            "evidence": row["notes"]
        })

fields = ["case_id", "reset", "enable", "input_a", "input_b",
          "expected_output", "observed_output", "pass_fail", "evidence"]
with OUT.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

passed = sum(r["pass_fail"] == "PASS" for r in rows)
failed = len(rows) - passed
lines = [
    "REFERENCE-MODEL VALIDATION LOG",
    "Model: Y = (~reset) & enable & input_a & input_b",
    "Note: This is a Python 4-state reference-model check, not an HDL simulator run.",
    "case_id,reset,enable,input_a,input_b,expected,observed,status"
]
for r in rows:
    lines.append(",".join([
        r["case_id"], r["reset"], r["enable"], r["input_a"], r["input_b"],
        r["expected_output"], r["observed_output"], r["pass_fail"]
    ]))
lines.append(f"SUMMARY,total={len(rows)},passed={passed},failed={failed}")
lines.append("OVERALL," + ("PASS" if failed == 0 else "FAIL"))
LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
if failed:
    raise SystemExit(1)
