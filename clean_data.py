import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Clustering
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# 3D Visulalisation
import plotly as py
import plotly.graph_objs as go

df = pd.read_csv("Kaggle related questions on Qoura - Questions.csv")
df.head()
df.info()
print(df.columns)
print(df.head())
print(df.info())

df = df.drop(columns=['Link'])

# Save cleaned dataset
df.to_csv('cleaned_quora_questions.csv', index=False)

print("Cleaned dataset saved successfully!")
print(df.head())
print(df.info())