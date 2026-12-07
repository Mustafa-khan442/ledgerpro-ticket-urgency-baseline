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

The baseline rule predicts High if the ticket text contains "missing" or "locked". Otherwise, it predicts Low.
The baseline achieved approximately 73% recall on High tickets, meaning it correctly identified 27 out of 37 actual High tickets.

It missed 10 High tickets because some High ticket templates do not contain the words "missing" or "locked".The baseline achieved 87.5% accuracy on the test set.

The baseline achieved 87.5% accuracy on the test set.

The dataset contains 216 Low tickets and 184 High tickets, so accuracy alone is not enough to evaluate performance. We also check High-ticket recall because missing urgent tickets is important.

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

