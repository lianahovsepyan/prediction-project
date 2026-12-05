
# Waiter Tips Prediction Project

## Project Overview

This project uses Machine Learning to predict the tip amount a waiter may receive based on restaurant customer information.

The prediction is made using **Linear Regression**, a supervised machine learning algorithm from the Scikit-Learn library.

The model uses the following features:
- Total bill
- Customer gender
- Smoker status
- Day of the week
- Time of day
- Number of people at the table

## Dataset

The project uses the Tips dataset, which contains 244 restaurant records.

Dataset source: [Tips Dataset](https://raw.githubusercontent.com/amankharwal/Website-data/master/tips.csv)

The dataset includes information about restaurant bills, tips, customers, and dining situations.

## Technologies Used

- **Python 3** – Main programming language.
- **Pandas** – Data loading and processing.
- **NumPy** – Numerical operations and array handling.
- **Plotly Express** – Interactive data visualization.
- **Scikit-Learn** – Data splitting, model training, and prediction.
- **Jupyter Notebook** – Interactive development and visualization.

## Data Visualization

Plotly Express was used to explore relationships and patterns in the dataset.

The project includes:
- **Scatter Plot:** Shows the relationship between the total bill and tip amount.
- **Scatter Plot by Gender:** Compares total bills and tips by gender, with party size represented by marker size.
- **Pie Chart:** Shows the distribution of total tips across different days of the week.

## Data Preprocessing

Before training the model, categorical features were converted into numerical values:

- Gender: Female = 0, Male = 1
- Smoker: No = 0, Yes = 1
- Day: Thursday = 0, Friday = 1, Saturday = 2, Sunday = 3
- Time: Lunch = 0, Dinner = 1

The target variable is the tip amount.

## Model Development

The project uses **Linear Regression** from `sklearn.linear_model`.

Linear Regression was selected because the goal is to predict a continuous numerical value — the tip amount.

The dataset was divided into:
- 80% training data
- 20% testing data

The model was trained using the training dataset and evaluated using the testing dataset.

## Model Performance & Evaluation

The model was evaluated using the R² score (`model.score()`).

**R² Score: 0.4429**

This means that the model explains approximately 44.29% of the variation in tip amounts in the test dataset.

## Example Prediction

The trained model was used to predict the tip for a new customer with the following information:

- Total bill: $24.50
- Gender: Male
- Smoker: No
- Day: Sunday
- Time: Dinner
- Party size: 3 people

**Predicted Tip: $3.70**

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/lianahovsepyan/prediction-project.git
   ```

2. Install the required libraries:

   ```bash
   python3 -m pip install pandas numpy plotly scikit-learn
   ```

3. Run the Python script:

   ```bash
   python3 solution.py
   ```

4. To explore the project and visualizations, open `Waiter_Tips_Prediction.ipynb` in Jupyter Notebook.

## Project Files

- `solution.py` – Python script containing the data processing, model training, evaluation, and prediction.
- `Waiter_Tips_Prediction.ipynb` – Jupyter Notebook containing the project workflow, analysis, and visualizations.
- `README.md` – Project documentation.
