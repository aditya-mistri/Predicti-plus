import os
import pickle
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import HistGradientBoostingClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, classification_report

os.makedirs('saved-models', exist_ok=True)

# Diabetes - XGBoost
print('Training Diabetes model (XGBoost)')
diabetes = pd.read_csv('datasets/diabetes.csv')
X = diabetes.drop(columns=['Outcome'])
y = diabetes['Outcome']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model_diab = XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42)
model_diab.fit(X_train, y_train)
y_pred = model_diab.predict(X_test)
print('Diabetes metrics:')
print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
print(classification_report(y_test, y_pred))
with open('saved-models/diabetes_model.sav', 'wb') as f:
    pickle.dump(model_diab, f)
print('Saved saved-models/diabetes_model.sav')

# Heart - HistGradientBoosting
print('\nTraining Heart model (HistGradientBoosting)')
heart = pd.read_csv('datasets/heart.csv')
X = heart.drop(columns=['target'])
y = heart['target']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model_heart = HistGradientBoostingClassifier(random_state=42)
model_heart.fit(X_train, y_train)
y_pred = model_heart.predict(X_test)
print('Heart metrics:')
print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
print(classification_report(y_test, y_pred))
with open('saved-models/hearts_model.sav', 'wb') as f:
    pickle.dump(model_heart, f)
print('Saved saved-models/hearts_model.sav')

# Parkinsons - XGBoost
print('\nTraining Parkinsons model (XGBoost)')
parkinsons = pd.read_csv('datasets/parkinsons.csv')
X = parkinsons.drop(columns=['status','name'])
y = parkinsons['status']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model_park = XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42)
model_park.fit(X_train, y_train)
y_pred = model_park.predict(X_test)
print('Parkinsons metrics:')
print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
print(classification_report(y_test, y_pred))
with open('saved-models/parkinsons_model.sav', 'wb') as f:
    pickle.dump(model_park, f)
print('Saved saved-models/parkinsons_model.sav')

print('\nAll models trained and saved.')
