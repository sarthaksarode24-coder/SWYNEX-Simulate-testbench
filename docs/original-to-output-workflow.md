# Original-to-output workflow

1. Preserved the supplied `practice-data.csv`, `data-dictionary.csv`, and `validation-template.csv` unchanged in `data/original/`.
2. Created a separate working copy of the 16-row practice input in `data/working/practice-data-working-copy.csv`.
3. Reused the Task 2 controller expression in `rtl/digital_controller.v`.
4. Created `tb/tb_digital_controller.v` to check all 16 supplied rows plus two synthetic edge cases.
5. Preserved the missing `input_a` field as blank in `synthetic-edge-cases.csv`; mapped it to `Z` only at the testbench boundary.
6. Ran the independent 4-state reference-model checker and wrote expected/observed outputs and a validation log under `results/`.
7. Completed the supplied validation template with one normal, one missing-input, and one constraint-violation case.
8. Documented assumptions and limitations in the report and README.
