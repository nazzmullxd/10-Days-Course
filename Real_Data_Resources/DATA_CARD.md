# Public handwriting data used by the executable bridge

Verified against the official UCI page and scikit-learn documentation on 14 December 2026.

- Dataset: Optical Recognition of Handwritten Digits, E. Alpaydin and C. Kaynak (1998), DOI [10.24432/C50P49](https://doi.org/10.24432/C50P49).
- Source and license: [UCI record](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits), CC BY 4.0. Retain attribution when sharing adaptations.
- Loader: [scikit-learn load_digits](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html). The bundled 1,797-image subset comes from the original test set. Each image has 8×8 intensities in 0–16 and a digit label.
- Availability: included with the installed scikit-learn package, so no network download is required when the notebook runs. Package installation requires connectivity unless cached.
- Original collection: UCI describes 43 writers and a writer-separated original train/test collection. The scikit-learn subset loader does not expose writer IDs. A new row-random split of this subset does not preserve or demonstrate new-writer separation.
- Suitability: small, nonmedical execution example for a real-data ML/CNN comparison. It is not ultrasound, a diabetes dataset, a novel research gap or clinical evidence.
- Analysis boundary: the paired image-row bootstrap assumes exchangeability of those rows and conditions on fitted systems; writer dependence is unverified. Do not claim unseen-writer or deployment inference.
- Labels: the bridge retains digits 3 and 8; label 0 means 3 and label 1 means 8. It prints the actual sample and partition counts and exports the manifest.

The original curriculum's medical dataset links remain reference leads. Their selected-release access, license, labels and patient/lesion mappings must be verified for each student's protocol. This package does not silently substitute the digits benchmark for a medical study.
