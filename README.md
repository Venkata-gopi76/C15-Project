<div align="center">

# Software Defect Prediction using Machine Learning

**Predicting defect-prone software modules early, using classic machine learning on the NASA JM1 dataset.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)
![Dataset](https://img.shields.io/badge/dataset-NASA%20JM1-informational)
![License](https://img.shields.io/badge/license-MIT-blue)
![Published](https://img.shields.io/badge/IJSDR-Vol.%209%20Issue%203-success)

*B.Tech Major Project, Department of Information Technology, Vasireddy Venkatadri Institute of Technology (VVIT), Nambur. Academic year 2023-24.*

</div>

---

## Table of Contents

- [About the Project](#about-the-project)
- [Key Features](#key-features)
- [Dataset](#dataset)
- [Methodology](#methodology)
- [Results](#results)
- [Known Limitations](#known-limitations)
- [Tech Stack](#tech-stack)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Documentation and Publication](#documentation-and-publication)
- [Future Scope](#future-scope)
- [Team](#team)
- [Acknowledgements](#acknowledgements)
- [License](#license)

---

## About the Project

A software defect is a bug or flaw that makes a program behave in an unexpected way. Defects found late in development cost far more time and money to fix than defects found early. Manual code review and testing help, but they are slow and easy to get wrong.

This project applies machine learning to historical software metrics (lines of code, cyclomatic complexity, Halstead measures, and similar) to flag modules that are likely to be defective **before** the testing phase. Four classifiers are trained, evaluated and compared on the NASA JM1 dataset: **Decision Tree, Naive Bayes, Random Forest and Support Vector Machine (SVM)**.

## Key Features

- Early detection of defect-prone modules
- Side-by-side comparison of four ML algorithms
- Standard evaluation: accuracy, precision, recall, F1-score, confusion matrix and 10-fold cross-validation
- Clean, reproducible command-line script
- Full academic documentation: project report, slides and a published journal paper

## Dataset

| Property | Value |
|----------|-------|
| Name | JM1 (NASA Promise repository) |
| Attributes | 22 |
| Instances | 10,885 |
| Faulty instances | 19.35% |

The dataset is **not stored in this repository**. See [`data/README.md`](data/README.md) for download instructions.

## Methodology

1. **Data collection**: load the JM1 software-metrics dataset.
2. **Preprocessing**: check for missing values, inspect correlations, scale selected features (Min-Max).
3. **Feature handling**: highly correlated features were reviewed because they contributed to mild overfitting.
4. **Split**: 80% training, 20% testing.
5. **Training**: Decision Tree, Naive Bayes, Random Forest (100 trees), linear SVM.
6. **Evaluation**: accuracy, precision, recall, F1-score, confusion matrix, 10-fold cross-validation.
7. **Model selection**: compare results and choose the best performer.

## Results

Test-set accuracy from the experiment in the project report (Chapter 5.8):

| Model | Accuracy |
|-------|---------:|
| Decision Tree | 99.95% |
| Random Forest | 99.86% |
| SVM (linear) | 99.86% |
| Naive Bayes | 98.16% |

Naive Bayes also scored 97.98% mean accuracy under 10-fold cross-validation.

## Known Limitations

Please read these before reusing the numbers above. They are stated openly so the results are interpreted correctly.

- **Label derived from features.** In the report's experiment, the target (`Successful` / `Redesign`) is computed from thresholds on the metrics `n`, `v`, `d`, `e` and `t`, and those same metrics are also in the feature set. The models are therefore partly relearning a rule, which inflates accuracy. The script's `--target defects` option predicts the dataset's real defect flag instead and gives a more realistic picture.
- **Class imbalance.** Only about 19% of JM1 modules are defective, so accuracy alone can mislead. Prefer precision, recall and F1 on the defective class.
- **Minor report inconsistency.** The report's discussion text mentions 98.7% accuracy for Random Forest, while the code output shows 99.86%. This README uses the code output.

## Tech Stack

| Area | Technology |
|------|-----------|
| Language | Python 3 |
| Machine learning | scikit-learn |
| Data handling | pandas, NumPy |
| Visualisation | matplotlib, seaborn, Plotly |
| Environment | Google Colab (original work) |

## Repository Structure

```text
C15-Project/
├── src/
│   └── defect_prediction.py      # Train and compare the four models
├── data/
│   └── README.md                 # How to obtain the JM1 dataset
├── docs/
│   ├── Project_Report.pdf        # Full B.Tech project report
│   ├── Project_Presentation.pptx # Project defence slides
│   ├── Research_Paper_IJSDR.pdf  # Published journal paper
│   ├── images/                   # Screenshots and diagrams
│   └── references/               # Reference list and citations
├── software/
│   └── scikit-learn_quick_guide.pdf
├── .github/                      # Issue and pull request templates
├── requirements.txt
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.9 or newer
- Git

### Installation

```bash
git clone https://github.com/Venkata-gopi76/C15-Project.git
cd C15-Project

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
```

### Run

Download `jm1.csv` into the `data/` folder (see [`data/README.md`](data/README.md)), then:

```bash
# Reproduce the experiment from the project report
python src/defect_prediction.py --data data/jm1.csv

# Predict the dataset's real defect label (stricter, more realistic)
python src/defect_prediction.py --data data/jm1.csv --target defects
```

The script prints cross-validation accuracy, a classification report, a confusion matrix and test accuracy for each model.

## Documentation and Publication

- [Project Report (PDF)](docs/Project_Report.pdf): full methodology, design and results
- [Project Presentation](docs/Project_Presentation.pptx): slides used for the project review
- [Research Paper (PDF)](docs/Research_Paper_IJSDR.pdf): *Software Defect Prediction Using Machine Learning Algorithms*, International Journal of Scientific Development and Research (IJSDR), Volume 9, Issue 3, March 2024, ISSN 2455-2631
- [References](docs/references/README.md): related work

## Future Scope

- Multi-label defect prediction
- Advanced techniques such as deep learning and ensemble stacking
- Explainable AI to show which metrics drive a prediction
- Imbalance handling (SMOTE, under-sampling) and cross-project evaluation
- Integration into CI/CD pipelines for automated defect alerts

## Team

| Name | GitHub |
|------|--------|
| Pikki Lovaraju | |
| Teela Kishore Kumar | |
| Valiboina Venkata Gopi | [@Venkata-gopi76](https://github.com/Venkata-gopi76) |
| Tumati Ramakotaiah | |
| Talluru Lalas Maruthi | [@Maruthi666](https://github.com/Maruthi666) |

**Project guide:** Mr. Y. Suresh, Assistant Professor, Department of Information Technology, VVIT.

## Acknowledgements

We thank our guide **Mr. Y. Suresh**, our project coordinator **Dr. B. Sai Jyothi**, the Head of Department **Dr. A. Kalavathi**, the Principal **Dr. Y. Mallikarjuna Reddy**, and the faculty and staff of the Department of Information Technology at Vasireddy Venkatadri Institute of Technology for their guidance and support. The NASA Promise repository provided the JM1 dataset.

## License

Released under the [MIT License](LICENSE).

---

<div align="center">If this project helped you, please consider giving it a star.</div>
