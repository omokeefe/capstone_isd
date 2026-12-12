# Workflow: Reproduce the Experiment

For requests to reproduce, rerun or check the conflict-resolution experiment from a clean copy of the repository, to confirm the report's results tables still match the code and the scenario, or to set up the experiment's Python environment on a new machine. The report's appendix (Appendix "Optimization Experiment Detail", `report/sections/09_appendices.tex`) describes the same procedure for a reader; keep the two in step.

## What it does

One scenario file and one scoring script produce every number in the report's results:

- `projects/nas-sos-capstone/simulation/scenario_base.yaml` — the four aircraft, the ten options, the rules and the costs. Each value's source and evidence grade is in `knowledge/models/experiment-scenario-numbers.md`.
- `projects/nas-sos-capstone/simulation/experiment_scoring.py` — scores every option with the truth model (OpenAP), lets each case (A to D) choose with only its own information, and writes the tables.
- `projects/nas-sos-capstone/simulation/scenario_definition_table.py` — writes the appendix's scenario definition (every value with its grade).
- `tools/run_experiment.py` — runs all of it in order (D-017): the model-conformance test (stops if the Python no longer matches the `.sysml` model, D-036), the scoring, the scenario definition, the two OpenAP figures, `syside check`, the diagram render and the report compile. The last three are skipped or can be turned off when the tool is not installed.

Outputs, all generated (never edit them by hand), in `projects/nas-sos-capstone/report/figures/tables/`, tagged `<scenario>_<fidelity>`:

| File | What it holds | Where the report uses it |
|---|---|---|
| `cases_*.csv/.tex` | One row per case: the option chosen and its cost to aircraft, airlines, sector and system | Section 6 (results) |
| `level_check_*.csv/.tex` | Whether each moved aircraft is better off at its new level (D-041) | Section 6 |
| `options_*.csv` | Every option scored by the truth model, per aircraft | Source for the matrix |
| `scoring_matrix_*.csv/.tex` | Every option against the reference and each case, each cell classed P / S / I / N / cost / selected | Appendix, scoring matrix |
| `scenario_definition_<scenario>.csv/.tex` | Every scenario value with its grade (Sourced, SME, Assumption, Derived) | Appendix, scenario definition |
| `verdicts_*.csv` | Verification verdict per definition and case | Appendix, thread trace (via `tools/export_report_tables.py`) |

Plus `projects/nas-sos-capstone/cameo_models/results/experiment_results.sysml` (the measured values the model's verification cases read) and the two figures `report/figures/b739_envelope.png` and `b739_fuelflow_altitude.png`.

## Steps

1. **Environment.** Python 3.14 (the results were produced with 3.14.2). From the repo root:

   ```
   python -m venv .venv
   .venv/Scripts/python.exe -m pip install -r projects/nas-sos-capstone/simulation/requirements.txt
   ```

   On macOS or Linux the interpreter is `.venv/bin/python`; use it in place of `.venv/Scripts/python.exe` below. Optional: the Syside CLI (model check and diagram render; needs a license key) and a TeX distribution with `latexmk` and `biber` (report compile).

2. **Tests.** `.venv/Scripts/python.exe -m pytest projects/nas-sos-capstone/simulation -q`. All must pass. A failure in `test_model_conformance.py` means the Python and the model disagree: stop and report it, do not edit the test to pass.

3. **Run the baseline.** `.venv/Scripts/python.exe tools/run_experiment.py --no-render --no-compile`. This is the configuration the report's body and appendix tables use (base scenario, truth model at the actual masses). Read the printed lines `case A: ...` to `case D: ...`: in the report's run, A and B choose O10 and C and D choose O4.

4. **Other configurations, if asked** (each writes its own tagged tables):

   ```
   .venv/Scripts/python.exe projects/nas-sos-capstone/simulation/experiment_scoring.py --fidelity nominalMass --no-sysml
   .venv/Scripts/python.exe projects/nas-sos-capstone/simulation/experiment_scoring.py --fidelity conceptual --no-sysml
   .venv/Scripts/python.exe projects/nas-sos-capstone/simulation/experiment_scoring.py --variation similar-weights --no-sysml
   ```

   Pass `--no-sysml` to these so the results `.sysml` file keeps the baseline run. If one was run without it, rerun step 3 last.

5. **Check the reproduction.** Compare the generated files with the committed ones, ignoring lines that only carry a run date:

   ```
   git diff --stat -I "[0-9]{4}-[0-9]{2}-[0-9]{2}" -- projects/nas-sos-capstone/report/figures/tables projects/nas-sos-capstone/cameo_models/results
   ```

   No output means the run reproduced the committed results exactly. Any file listed differs in substance: show the diff to the user (`git diff -I ... -- <file>`) and say whether the cause is a code or scenario change in the working tree (`git status`) or a difference in the environment (package versions). Do not commit regenerated files unless the user asks.

6. **Report and model, if the tools are installed.** Render the diagrams per [render-sysml-diagrams.md](render-sysml-diagrams.md) and compile per [compile-report.md](compile-report.md); or drop `--no-render --no-compile` from step 3 to have the runner do both.

7. **Log** the run in today's journal: the configurations run, the four choices, and whether step 5 was clean.

## Changing the scenario

Change a value in `scenario_base.yaml`, never in a generated table. If the value's grade or basis changes, update the row in `scenario_definition_table.py` and in `knowledge/models/experiment-scenario-numbers.md` in the same change, then rerun steps 2 to 5. A new key in the YAML that names a model attribute (camelCase) must also exist in the model, or `test_model_conformance.py` fails (D-025).
