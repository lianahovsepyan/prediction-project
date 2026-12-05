
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load the dataset
url = "https://raw.githubusercontent.com/amankharwal/Website-data/master/tips.csv"
data = pd.read_csv(url)

# Encode categorical features
data["sex"] = data["sex"].map({"Female": 0, "Male": 1})
data["smoker"] = data["smoker"].map({"No": 0, "Yes": 1})
data["day"] = data["day"].map({
    "Thur": 0,
    "Fri": 1,
    "Sat": 2,
    "Sun": 3
})
data["time"] = data["time"].map({
    "Lunch": 0,
    "Dinner": 1
})

# Select features and target
X = data[["total_bill", "sex", "smoker", "day", "time", "size"]].to_numpy()
y = data["tip"].to_numpy()

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create and train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate the model
r2_score = model.score(X_test, y_test)
print(f"Model R² Score: {r2_score:.4f}")

# Predict the tip for a new customer
# Male, non-smoker, Sunday, dinner, 3 people, total bill $24.50
new_customer = np.array([[24.50, 1, 0, 3, 1, 3]])

predicted_tip = model.predict(new_customer)
print(f"Predicted Tip: ${predicted_tip[0]:.2f}")

