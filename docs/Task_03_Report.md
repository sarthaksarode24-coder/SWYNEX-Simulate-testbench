# VLSI Design Internship — Task 03
## Simulate Testbench: Digital Controller

### 1. Objective
Create a Verilog testbench for the digital controller, apply the supplied practice vectors, compare expected and observed outputs, and document assumptions, decisions, validation evidence, and limitations.

### 2. Source inputs
The original `practice-data.csv` contains 16 records and these six fields:
`case_id`, `reset`, `enable`, `input_a`, `input_b`, and `expected_output`.
The supplied `data-dictionary.csv` describes the fields as fictional practice values. The original files are preserved in `data/original/`; a separate working copy is stored in `data/working/`.

### 3. Design carried forward from Task 2
The Task 2 combinational logic is reused without changing its normal binary-input behavior:

```verilog
assign y = (~reset) & enable & input_a & input_b;
```

- `reset` is active-HIGH and has priority.
- `enable` is active-HIGH.
- `input_a` and `input_b` must both be HIGH for `y` to become HIGH.
- The design is combinational; there is no clock.

### 4. Testbench approach
`tb/tb_digital_controller.v` instantiates `digital_controller` and checks:
- All 16 supplied practice-data rows.
- `MISSING_A`: a synthetic missing-input case. The CSV field is intentionally blank and is represented by `Z` at the Verilog testbench boundary.
- `INVALID_RESET`: a synthetic constraint-violation case. `reset=X` violates the documented requirement that inputs be known binary values (`0` or `1`).

The testbench uses case equality (`===`) so the two expected unknown (`X`) outcomes can be checked explicitly.

### 5. Validation summary
The independent 4-state reference-model check produced:
- Total checks: 18
- Passed: 18
- Failed: 0
- The only supplied practice vector with output `1` is T08 (`reset=0`, `enable=1`, `input_a=1`, `input_b=1`).

Detailed results are in `results/reference-model-validation.csv` and `results/reference-model-validation.log`. The three required summary checks are recorded in `data/working/validation-template-completed.csv`.

### 6. Assumptions and decisions
1. The Task 2 Boolean expression is the baseline; it is retained exactly for ordinary 0/1 inputs.
2. All four inputs are one-bit logic signals. No physical units apply.
3. Valid hardware input values are known binary levels (`0` or `1`).
4. The missing-input test uses a blank CSV field and drives `Z` in simulation to represent an unconnected input.
5. The constraint-violation test drives `X` on `reset` to represent an unknown/invalid logic level.
6. Under Verilog 4-state bitwise logic, the invalid `X`/`Z` cases propagate an unknown result. A PASS on these rows means the observed `X` matches the expected `X`; it does not mean the invalid input is accepted as a valid operating condition.
7. Only the supplied fictional practice data and clearly labeled synthetic edge cases are used.

### 7. Limitations and reproducibility
- This project is a simulation exercise, not a physical hardware test.
- The controller is combinational and has no clock, timing protocol, or state machine.
- `X` and `Z` are simulation values; real hardware requires defined electrical input levels and suitable input conditioning.
- The generation environment did not have an HDL simulator available. Therefore, the included 18/18 log is explicitly an independent Python 4-state reference-model check, **not** a claimed Vivado/ModelSim simulation result.
- The Verilog RTL and testbench are ready to run in Vivado. Before final submission, run Behavioral Simulation in Vivado and save the actual waveform and console screenshots in `results/`.

### 8. Run in Vivado
1. Extract the ZIP.
2. Create or open an RTL project in Vivado.
3. Add `rtl/digital_controller.v` as a Design Source.
4. Add `tb/tb_digital_controller.v` as a Simulation Source.
5. Set `tb_digital_controller` as the simulation top.
6. Select **Run Simulation → Run Behavioral Simulation**, then run all.
7. Confirm the console summary reports `total=18`, `passed=18`, `failed=0`, and `OVERALL,PASS`.
8. Save a readable waveform screenshot and console screenshot under `results/`.

### 9. Files
- `rtl/digital_controller.v` — controller RTL.
- `tb/tb_digital_controller.v` — 18-case Verilog testbench.
- `data/original/` — unchanged supplied CSV inputs.
- `data/working/` — working copy, synthetic edge cases, and completed validation template.
- `results/` — reference-model results and log.
- `scripts/run_reference_validation.py` — reproducible 4-state reference-model checker.
