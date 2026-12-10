# ANSC 597 project: start here

Everything for your project, in one folder. Download the files you need; keep the three .html files together in
one folder, so the links between them work.

| File | What it is | Open it when |
|---|---|---|
| `ANSC597_Project_Steps.html` | the step-by-step guide: one step at a time, narrowed to your data | you are not sure what comes next |
| `ANSC597_Project_Guide.html` | the same guide, all on one page | you want to see the whole road |
| `ANSC597_CheatSheet.html` | a template and an example for every task, by ID | you know the task, not the code |
| `empty_project.zip` | your project's code with nothing filled in: unzip it and work in it | you start |
| `example_project_phones.zip` | the same code, filled in and working on the phone data | you are not sure what goes where |

The folders `empty_project/` and `example_project_phones/` are the same as the two .zip files.

## A number or a label?
One line in `project.yaml` decides it: `task: regression` when the target is a number (a weight, minutes, a count),
`task: classification` when it is a label (sick or healthy, short, medium or long). The scripts and the configs
are the same either way. In the cheat sheet, the panel *A number or a label?* at the top lists the templates for
each side. The phone example does both: it predicts `minutes` as it comes; set `task: classification` and
`target: battery_class` to predict a label.

## Your first hour
1. Unzip `empty_project.zip`; put your data file in `data/raw/`.
2. In `project.yaml`, replace every CHANGE_ME: the file, `task`, `target`, `not_features`; set `id_col` or
   `time_col` if your data have them.
3. Run `01_clean.py` (add your cleaning there), then `02_split.py`.
4. Run `04_run.py` as it comes (its first line points to `configs/dummy.yaml`): your first run, the floor.
5. Point `03_search.py` to `configs/forest.yaml` and run it; then `see_runs.py`.
6. Write your first line in the decisions table in `README.md`.
