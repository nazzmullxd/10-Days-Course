# Analyze your own paired prediction files

`analyze_project_predictions.py` analyzes a binary experiment with any two arms and matching seed sets. It does not train, tune thresholds or certify study validity. Export a deidentified CSV with:

```csv
run_id,arm,seed,id,group,label,score,partition
```

Each row is one actual prediction. Labels are 0/1 and scores refer to class 1. IDs, labels and groups must align across arms and seeds. Keep all records of a group in one partition. If records are truly independent, group can equal ID; do not invent patient/writer independence where metadata are missing.

Run from an environment with the course requirements installed:

```powershell
python analyze_project_predictions.py predictions.csv --reference A --intervention B --threshold 0.5 --partition test --out project_analysis
```

Use the threshold fixed by the approved protocol. The script validates identity/coverage, computes per-run confusion-matrix metrics, AUROC, average precision and Brier score, then estimates a seed-averaged paired macro-F1 difference using group bootstrap. It exports metrics, actual resampling draws, a summary and a figure.

The interval conditions on fixed fitted models and assumes the sampled groups support the intended inference. It does not cover retraining, label or future-setting uncertainty, and it does not establish equivalence. Interpret the exported effect and interval using Class 08; link the files into the Class 09 claim ledger.

The bundled real-data bridge has no writer IDs. Its image-row bootstrap is explicitly conditional on row-exchangeability assumptions and cannot establish unseen-writer performance. The medical track requires actual audited grouping and permissions, not the handwriting example's assumptions.
