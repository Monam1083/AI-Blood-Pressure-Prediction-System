import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import pandas as pd

df = pd.read_csv("dataset1.csv")
print(df.head())
print(df.columns)

# Load Dataset
df = pd.read_csv("dataset1.csv")

# Features
X = df[['age',           
        'height',
        'weight',
        'ap_hi',
        'ap_lo',
        'cholesterol',
        'gluc',
        'smoke',
        'alco',
        'active']]

# Target
y = df['cardio']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Logistic Regression
logistic = LogisticRegression(max_iter=1000)
logistic.fit(X_train, y_train)

# Decision Tree
tree = DecisionTreeClassifier()
tree.fit(X_train, y_train)

# Random Forest
forest = RandomForestClassifier()
forest.fit(X_train, y_train)

# Accuracy
print("Logistic Accuracy:",
      accuracy_score(y_test,
      logistic.predict(X_test)))

print("Decision Tree Accuracy:",
      accuracy_score(y_test,
      tree.predict(X_test)))

print("Random Forest Accuracy:",
      accuracy_score(y_test,
      forest.predict(X_test)))

# Save Models
joblib.dump(logistic, 'models/logistic.pkl')
joblib.dump(tree, 'models/tree.pkl')
joblib.dump(forest, 'models/forest.pkl')

print("Models Saved Successfully")



