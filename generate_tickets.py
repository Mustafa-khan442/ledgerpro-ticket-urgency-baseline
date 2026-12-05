import pandas as pd
import random
random.seed(10)
templates= [
    {
        "Subject": "Salary payment missing",
        "Body": "My salary has not arrived.",
        "Category": "Payroll",
        "Urgency": "High"
    },
    {
        "Subject": "Account is locked",
        "Body": "I cannot access my account.",
        "Category": "Account Access",
        "Urgency": "High"
    },
    {
    "Subject": "Invoice formatting issue",
    "Body": "Please correct the invoice format.",
    "Category": "Payments",
    "Urgency": "Low"
},
{
    "Subject": "Salary slip request",
    "Body": "Please send me my salary slip.",
    "Category": "Payroll",
    "Urgency": "Low"
}
]
tickets=[]
for i in range(400):
    ticket=random.choice(templates)
    tickets.append(ticket.copy())
df=pd.DataFrame(tickets)
print(df,len(df))
print(df['Urgency'].value_counts())
df.to_csv('tickets.csv',index=False)