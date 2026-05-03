import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Load CSV
df = pd.read_csv("Mall_Customers.csv")

# Select features
X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

# Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train model
model = KMeans(n_clusters=5, random_state=42, n_init=10)
model.fit(X_scaled)

def predict_cluster(income, score):
    scaled = scaler.transform([[income, score]])
    return int(model.predict(scaled)[0])