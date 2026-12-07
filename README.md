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

## Baseline Method
The baseline rule predicts High if the ticket text contains "missing" or "locked". Otherwise, it predicts Low.
## Tools
- Python
- Pandas
- GitHub

## Project Status
Repository setup completed.
## How to Run


## How to Run


## How to Run

First, generate the tickets:

```bash
python generate_tickets.py
```

Then, train the baseline model:

```bash
python train_model.py
```

