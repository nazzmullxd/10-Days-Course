# SYNTHETIC TEACHING EXAMPLE — NOT FOR SUBMISSION

## Title

Class weighting under fixed synthetic evaluation: a controlled Random Forest teaching experiment

## Abstract

A training intervention can improve validation performance without improving independent evaluation. This synthetic teaching experiment compares unweighted and class-weighted Random Forests using fixed partitions, a threshold of 0.50 and three paired training seeds. Mean paired macro-F1 changed by +0.72 percentage points on validation, −2.29 on internal test and −1.09 on external test. All exploratory conditional 95% percentile intervals included zero. These results do not establish a consistent benefit or equivalence and cannot support clinical inference.

## Keywords

controlled evaluation; Random Forest; class weighting; synthetic data; reproducibility

## Introduction

Classification models are often evaluated using observations from their development setting. Such evaluation alone cannot establish performance in an independent setting. Whether a change to the training objective produces consistent gains across those settings is therefore a question requiring matched evaluation. In this synthetic teaching experiment, we compare unweighted and class-weighted Random Forests under fixed internal and external evaluation conditions. This example illustrates scientific reporting; it makes no verified novelty claim.

## Related work

A real research manuscript requires a verified literature synthesis and a justified gap. This teaching case has not established those prerequisites. The Class 02 breast-ultrasound examples are a separate exercise and are not evidence of novelty for this synthetic experiment.

## Methods

600 source rows and 200 independently generated external rows; five normal features with a nonlinear stochastic binary label mechanism. External feature 1 receives a +1 measurement shift after label generation.

Source rows split into 360 training, 120 validation and 120 internal test using stratified 60/20/20 splitting. Every row is its own independent group. The external cohort has 200 rows.

Four Random Forest arms cross class weighting (none / balanced) and depth (unrestricted / maximum 3). Primary teaching contrast B−A holds depth unrestricted.

Three paired seeds (11, 22, 33), fixed final 80 trees, square-root feature subsampling. Intermediate tree stages are descriptive; the final model is not selected using validation or test metrics.

Macro-F1 is primary, threshold 0.50. Report class-specific sensitivity and specificity as secondary outcomes. Independent cohorts are evaluated after model development.

Class 08 adds exploratory paired group-bootstrap percentile intervals, 2,000 valid draws per cohort, averaging paired differences over fixed fitted seeds. They omit retraining uncertainty.

## Results

Mean paired macro-F1 differences (weighted minus unweighted) were +0.72 pp on validation (conditional 95% interval −3.32 to +4.38), −2.29 pp on internal test (−5.64 to +0.81), and −1.09 pp on external test (−4.22 to +1.95). External sensitivity decreased by 5.19 pp while specificity increased by 2.17 pp, descriptively. All macro-F1 intervals included zero.

## Discussion

The small validation improvement did not translate into consistently positive independent-test differences. The external sensitivity–specificity trade-off suggests that operating behavior should be examined rather than relying on a single aggregate metric. Changes in score distributions are a plausible explanation, not a demonstrated mechanism. The evidence does not establish equivalence, superiority or clinical usefulness.

## Limitations

Synthetic reference data; no clinical interpretation.
Bootstrap conditional on fixed fitted models; not retraining uncertainty.
NumPy RNG differs from browser RNG, so exact resamples differ.
Additional statistical analyses are instructional/exploratory. Three fitted seeds and one synthetic generator limit scope; the bootstrap does not capture retraining variability.

## Conclusion

Under this fixed synthetic protocol, class weighting did not consistently improve independent-cohort macro-F1. Further independently justified evaluation would be needed before claiming a general benefit.

## References / source ledger

Course artifact: Research_by_Design_Class_07_Experiment_Lab.ipynb
Course artifact: Research_by_Design_Class_08_Statistics_Lab.ipynb
Evidence: Research_by_Design_Class_08_Evidence_Bundle.json
These are teaching artifacts, not scholarly references.

## Reproducibility and declarations

Synthetic observations only; no clinical data. Protocol fingerprint: 1ccd7e2c24888f85effd51a75d0e6c52118d072c7187c8b37c6e839004344ed9
Manifest fingerprint: 714952cff21d07b5b83f5fcebb1fb427ca6389e7f8b11beb8db66abd33384f5f
Class 07 reference SHA-256: 4b7b575316de286864ea20ee70ecb2123ff97bea355e1f0e26b05b00f99ecb10
Instructor review required. No publication or authorship implied.

## Transfer exercise
