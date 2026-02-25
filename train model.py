import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
import pickle

# 1. Load your dataset
df = pd.read_csv('StudentsPerformance.csv')

# 2. Calculate Average Score (this is what we want to predict)
df['average_score'] = df[['math score', 'reading score', 'writing score']].mean(axis=1)

# 3. Convert text to numbers so the computer can understand
encoders = {}
for col in ['gender', 'race/ethnicity', 'parental level of education', 'lunch', 'test preparation course']:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# 4. Define Inputs (X) and Output (y)
X = df[['gender', 'race/ethnicity', 'parental level of education', 'lunch', 'test preparation course']]
y = df['average_score']

# 5. Train the Model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = LinearRegression()
model.fit(X_train, y_train)

# 6. Save the Model and the Encoders to a file
with open('student_model.pkl', 'wb') as f:
    pickle.dump({'model': model, 'encoders': encoders}, f)

print("Success! 'student_model.pkl' has been created.")