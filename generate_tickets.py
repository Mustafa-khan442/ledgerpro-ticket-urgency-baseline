
import random
import csv

random.seed(10)

templates = [
    # HIGH urgency - Payroll
    ("Salary missing urgently", "My salary is missing and I need it immediately.", "Payroll", "High"),
    ("Salary payment delayed", "My salary payment is missing. Please resolve urgently.", "Payroll", "High"),
    ("Payroll deadline approaching", "The payroll deadline is today. Please fix this.", "Payroll", "High"),
    ("Urgent salary issue", "My salary has not arrived and this is urgent.", "Payroll", "High"),

    # HIGH urgency - Account Access
    ("Account locked urgently", "My account is locked and I cannot work.", "Account Access", "High"),
    ("Cannot access locked account", "My account is locked. Please unlock it urgently.", "Account Access", "High"),
    ("Critical login problem", "I am locked out of my account before an important deadline.", "Account Access", "High"),
    ("Urgent account access", "My account is locked and I need immediate access.", "Account Access", "High"),

    # HIGH urgency - Payments
    ("Payment deadline today", "The payment deadline is today. Please resolve this.", "Payments", "High"),
    ("Urgent invoice payment", "My invoice payment is missing and needs immediate attention.", "Payments", "High"),
    ("Payment blocked", "My payment is blocked and the deadline is approaching.", "Payments", "High"),
    ("Critical payment issue", "Please fix my missing payment urgently.", "Payments", "High"),

    # LOW urgency - Payroll
    ("Salary slip request", "I need a copy of my previous salary slip.", "Payroll", "Low"),
    ("Payroll information", "Please explain the salary calculation process.", "Payroll", "Low"),
    ("Tax deduction question", "I have a question about my salary tax deduction.", "Payroll", "Low"),
    ("Payslip format", "Can you provide the payslip in PDF format?", "Payroll", "Low"),

    # LOW urgency - Account Access
    ("Update profile details", "I want to update my account profile information.", "Account Access", "Low"),
    ("Password change request", "I would like to change my password.", "Account Access", "Low"),
    ("Username question", "How can I update my username?", "Account Access", "Low"),
    ("Account settings help", "Please guide me through my account settings.", "Account Access", "Low"),

    # LOW urgency - Payments
    ("Invoice copy request", "Please send me a copy of my invoice.", "Payments", "Low"),
    ("Payment confirmation", "I would like confirmation of my previous payment.", "Payments", "Low"),
    ("Billing information", "I have a question about my billing details.", "Payments", "Low"),
    ("Invoice format question", "Can I receive my invoice in PDF format?", "Payments", "Low"),
]

tickets = []

for i in range(400):
    subject, body, category, urgency = random.choice(templates)

    tickets.append({
        "Subject": subject,
        "Body": body,
        "Category": category,
        "Urgency": urgency
    })

with open("tickets.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["Subject", "Body", "Category", "Urgency"]
    )
    writer.writeheader()
    writer.writerows(tickets)

print("Generated 400 tickets successfully!")

print("\nClass distribution:")
for label in ["High", "Low"]:
    count = sum(1 for ticket in tickets if ticket["Urgency"] == label)
    print(label, count)
