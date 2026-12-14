# Scientific source and verification register

Checked 14 December 2026. References identify real sources; they do not certify a student's gap, dataset readiness or scientific claim. No paper identifiers or findings were invented for the demonstrations. The A–H search corpus and coverage matrices are explicitly fictional logic exercises.

## Reading and data identity

| Source | Verified identity and use | Remaining student work |
|---|---|---|
| [DiaBD: A diabetes dataset for enhanced risk analysis and research in Bangladesh](https://pubmed.ncbi.nlm.nih.gov/40612465/), Prama et al., Data in Brief (2025), DOI 10.1016/j.dib.2025.111746 | Publication metadata verified against PubMed. A real dataset-paper seed for critical reading. The PMC endpoint returned a browser check in this environment. | Obtain and inspect full relevant text, selected release, label definition, permissions and exact proposed comparison. No new finding is inferred here. |
| [BUS-BRA: A breast ultrasound dataset for assessing computer-aided diagnosis systems](https://aapm.onlinelibrary.wiley.com/doi/10.1002/mp.16812), Gómez-Flores et al., Medical Physics (2024), DOI 10.1002/mp.16812 | Title/DOI verified through publisher indexing and the [NLM catalog](https://datasetcatalog.nlm.nih.gov/dataset?q=0002125453). Original course seed retained. | Verify the actual archive, terms, patient identifiers and task mapping. Secondary license descriptions differ; do not rely on a mirror's summary. |
| [Curated benchmark dataset for ultrasound based breast lesion analysis](https://pubmed.ncbi.nlm.nih.gov/38297002/), Pawłowska et al., Scientific Data 11, 148 (2024), DOI 10.1038/s41597-024-02984-z | Publication metadata verified. The [TCIA collection](https://www.cancerimagingarchive.net/collection/breast-lesions-usg/) identifies its data citation and access table. | Inspect the selected release and clinical mapping before lesion/patient-level analysis. Access-table image counts are not automatically independent-subject sample sizes. |
| [Breast Ultrasound AI Under Dataset Shift: A Patient-Leakage-Aware Benchmark](https://www.mdpi.com/2075-4418/16/10/1537), Lulu Wang, Diagnostics 16(10), 1537 (2026), DOI 10.3390/diagnostics16101537 | Publisher identity and methods inspected. This is a real close-study lead for testing broad claims about the absence of external evaluation. | Compare the exact intended intervention, protocol and follow-up literature. Its existence does not establish that any narrower candidate gap is open. |

These four sources are starting points, not a completed systematic review or a ready-made scientific gap. `Dossier_Templates/Literature_Seed_Register.csv` preserves identity checks without filling in unverified findings. Students must produce their own full-text literature matrix with source locations and contrary evidence.

## Search and metadata methods

- [Crossref REST API documentation](https://www.crossref.org/documentation/retrieve-metadata/rest-api/): metadata lookup and identifier matching. Metadata establish identity; they do not establish that an extracted scientific assertion is true.
- [Crossref identifier lookup guidance](https://support.crossref.org/hc/en-us/articles/213420286-Looking-up-metadata-and-identifiers): verify title and bibliographic context before accepting a candidate identifier.

## Implementation and statistical definitions

- [scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html): training-only fitting and pipelines; applies to Classes 04–07.
- [Logistic regression](https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression), [decision trees](https://scikit-learn.org/stable/modules/tree.html), and [forest ensembles](https://scikit-learn.org/stable/modules/ensemble.html#forest): implementation conventions differ from deliberately simplified browser learners.
- [PyTorch CrossEntropyLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html): logits, target conventions, class weights and reduction denominator. This definition governs the Class 06 weighted-mean correction.
- [PyTorch autograd](https://docs.pytorch.org/docs/stable/autograd.html) and [torch.nn.Module](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html): derivatives, train/eval behavior and parameter state are distinct mechanisms.
- [scikit-learn model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html): metric conventions, class averaging and score-based evaluation. Always state the positive class, threshold and averaging rule.
- [scikit-learn calibration](https://scikit-learn.org/stable/modules/calibration.html): reliability diagrams and the distinction between probability error and calibration alone.

The course derives small numerical examples directly; it does not copy tutorials or reproduce copyrighted chapters. Historical synthetic reference outputs remain separate from newly executed outputs under the actual installed environment. The executable notebooks record their environments and outputs.

## Executed real-data bridge

[UCI Optical Recognition of Handwritten Digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits) identifies Alpaydin and Kaynak (1998), DOI 10.24432/C50P49, and CC BY 4.0. [load_digits documentation](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html) identifies the bundled 1,797-image subset and 8×8 representation. The bridge runs offline once dependencies are installed. See `Real_Data_Resources/DATA_CARD.md` for attribution and the missing writer-ID limitation.

No new medical-data experiment was executed. Students may retain the original tabular or imaging track after independently verifying selected-release access, permissions, eligibility and grouping. The public handwriting example teaches a real execution workflow without pretending to answer the medical research question.
