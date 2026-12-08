import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score
df=pd.read_csv('train_test_split.csv')
train_data=df[df['Split']=='Train']
test_data=df[df['Split']=='Test']
X_train = train_data["Text"]
Y_train=train_data['Urgency']
X_test=test_data['Text']
Y_test=test_data['Urgency']
model=Pipeline([('tfidf',TfidfVectorizer()),
                    ("classifier", LogisticRegression(max_iter=1000))])
model.fit(X_train,Y_train)
predictions=model.predict(X_test)
accuracy=accuracy_score(Y_test,predictions)
print(accuracy*100)
results = pd.DataFrame({    "Text": list(X_test),
                            "Actual": list(Y_test),
                            "Predicted": list(predictions)})
results.to_csv('results.csv',index=False)
