# Task 03 — Simulate Testbench

**Project:** Digital Controller (Simulated)  
**Internship:** VLSI Design Internship

## Deliverables
- `rtl/digital_controller.v` — Task 2 combinational logic reused as the DUT.
- `tb/tb_digital_controller.v` — Verilog testbench for 16 supplied vectors plus two synthetic edge cases.
- `data/original/` — unchanged supplied input CSV files.
- `data/working/` — working copy, synthetic edge cases, and completed validation template.
- `results/reference-model-validation.csv` and `.log` — independent 4-state reference-model evidence.
- `docs/Task_03_Report.md` and `.pdf` — short report with assumptions, decisions, limitations, and run instructions.

## Logic
`y = (~reset) & enable & input_a & input_b`

`reset` is active-HIGH and has priority. The design is combinational and has no clock.

## Validation
The independent Python reference-model checker reports 18/18 matching cases. The Verilog testbench contains the same cases and is ready for Vivado. **Important:** the included log is not a Vivado/ModelSim run. Run the testbench in an HDL simulator and save actual waveform/console screenshots before submitting if your reviewer requires simulator-generated evidence.

## Run the reference-model check
From this folder:

```bash
python scripts/run_reference_validation.py
```

## Run the Verilog testbench in Vivado
1. Add `rtl/digital_controller.v` as a Design Source.
2. Add `tb/tb_digital_controller.v` as a Simulation Source.
3. Set `tb_digital_controller` as the simulation top.
4. Run **Behavioral Simulation** and choose **Run All**.
5. Confirm `SUMMARY,total=18,passed=18,failed=0` and `OVERALL,PASS`.
6. Save the actual waveform and console screenshots in `results/`.

## Assumptions and limitations
- Inputs are one-bit signals; valid values are `0` and `1`.
- A blank `input_a` in the synthetic missing-input CSV is driven as `Z`.
- `reset=X` is used as a synthetic invalid/unknown input.
- Verilog propagates X for these invalid cases. Their PASS status means expected X equals observed X, not that X/Z are valid hardware inputs.
- Only fictional supplied data and clearly labeled synthetic cases are used.
