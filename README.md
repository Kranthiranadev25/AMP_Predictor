# AMP Predictor

## Overview

This project is, about predicting if a peptide sequence is an Antimicrobial Peptide or not using Machine Learning. The Antimicrobial Peptide predictor uses Machine Learning to figure out if a peptide sequence's an Antimicrobial Peptide or a non Antimicrobial Peptide.

## Dataset

* Total Sequences: 6338

* Antimicrobial Peptide: 2638

* non Antimicrobial Peptide: 3700

## Feature Engineering

* We looked at the Amino Acid Composition

* We also looked at the Dipeptide Composition

*. The Sequence Length of the peptide sequences.

## Models Evaluated

* We tried Logistic Regression

* We tried Decision Tree

* We tried Random Forest

* We tried Support Vector Machine

* We tried Gradient Boosting

* We tried XGBoost to see which one works best for Antimicrobial Peptide prediction.

## Best Model

The Random Forest model using the 50 features worked the best for Antimicrobial Peptide prediction.

### Performance

| Metric    | Score  |

| --------- | ------ |

| Accuracy  | 91.56% |

| Precision | 91.03% |

Recall    | 88.45% |

| F1 Score  | 89.72% |

| ROC-AUC   | 0.964  |

| PR-AUC    | 0.949  |

## Explainability

We used Feature Importance and SHAP Analysis to understand how the model works for Antimicrobial Peptide prediction.

The key features that helped the model predict Antimicrobial Peptide sequences included:

* Methionine

* The length of the peptide sequence

* Lysine

* Aspartic Acid

* Arginine

## Deployment

The Antimicrobial Peptide predictor model is deployed using Streamlit. It can predict Antimicrobial Peptide sequences in real time.

## Report
https://drive.google.com/file/d/1A-a30tFZm4_iRC-VDFkjuO_bFk9MiQ74/view?usp=drive_link

## Author

Kranthi
