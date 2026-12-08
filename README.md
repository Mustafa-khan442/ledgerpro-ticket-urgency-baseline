# LedgerPro Ticket Urgency Baseline

## Project Overview
This project generates synthetic customer support tickets
for a fictional accounting firm called LedgerPro.

The goal is to build a simple baseline system that predicts
ticket urgency using keyword-based rules.

## Dataset
- Approximately 400 synthetic support tickets.
- Subject
- Body
- Category
- Urgency


## Baseline Rule

## Baseline Rule

The baseline predicts High if the ticket text contains
"missing" or "locked". Otherwise, it predicts Low.

The baseline achieved 87.5% accuracy on the test set
and approximately 73% recall on High tickets
(27 out of 37 actual High tickets).

It missed 10 High tickets because some urgent ticket
templates do not contain "missing" or "locked".

The dataset contains 216 Low tickets and 184 High tickets.
Therefore, accuracy alone is not enough to evaluate
performance. We also check High-ticket recall because
missing urgent tickets is important.
## Machine Learning Classifier

We trained a machine learning classifier using
TF-IDF and Logistic Regression.

TF-IDF converts ticket text into numerical features
so the model can learn from the words in each ticket.

Logistic Regression was selected because it is a
simple and efficient classification algorithm for
text-based tasks.

The model was trained using the training dataset
and evaluated on the same test split as the baseline.

The classifier's accuracy and predictions are saved
in results.csv.

## Tools
- Python
- Pandas
- GitHub

## Project Status
Repository setup completed.


## How to Run

First, generate the tickets:

```bash
python generate_tickets.py
```

Then, train the baseline model:

```bash
python train_model.py
```
python train_classifier.py
The classifier saves its test predictions in results.csv.