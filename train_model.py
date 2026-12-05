import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
df=pd.read_csv('tickets.csv')
X=df['Subject']+""+df['Body']
Y=df['Urgency']
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=32,stratify=Y)
def baseline_rule(text):
    text=text.lower()
    if 'missing' in text or 'locked' in text:
        return 'High'
    else:
        return'Low'
predictions=X_test.apply(baseline_rule)
accuracy=accuracy_score(Y_test,predictions)

print("Actual:", list(Y_test))
print("Predicted:", list(predictions))
print("Baseline Accuracy:", accuracy * 100, "%")