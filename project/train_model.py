import numpy as np
import pandas as pd
import gradio as gr

import matplotlib.pyplot as plt
from rich.jupyter import display
from sklearn.metrics import classification_report, ConfusionMatrixDisplay
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier

# load and inspect the dataset
data = pd.read_csv('Financial_Transactions.csv')
print(data.head())
print(data.columns)

#Now we get our variables
x = data.drop(['isFraud'], axis=1)
y = data['isFraud']

#Now we split the data
x_train, x_test, y_train, y_test = train_test_split(x, y)

# Select and keep the two inputs we plan to use in Gradio
x_train = x_train[["type", "amount"]].copy()
x_test = x_test[["type", "amount"]].copy()
transaction_types = sorted(x_train["type"].dropna().unique().tolist())

# Fill missing amount using the median from thr training set
median_amount = x_train["amount"].median()
x_train["amount"] = x_train["amount"].fillna(median_amount)
x_test["amount"] = x_test["amount"].fillna(median_amount)

# Convert transaction types into numeric columns
x_train = pd.get_dummies(x_train, columns=["type"], dummy_na=True, dtype=int)
x_test = pd.get_dummies(x_test, columns=["type"], dummy_na=True, dtype=int)

# Here we match the test columns to the the training columns
x_test = x_test.reindex(columns=x_train.columns, fill_value=0)

# Now we scale the data
scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

# At this point we instatiate  and train the model
model = MLPClassifier(max_iter=1000, alpha=1)
model.fit(x_train, y_train)
print("Model Accuracy on training set:", model.score(x_train, y_train))
print("Model Accuracy on Test Set:", model.score(x_test, y_test))

# Evaluate predictions on the test set
y_pred = model.predict(x_test)
print(classification_report(
    y_test,
    y_pred,
    labels=[0,1],
    target_names=["Non-fraud", "Fraud"],
    digits=3
))

#To save the confusion matrix chart
display = ConfusionMatrixDisplay.from_predictions(
    y_test,
    y_pred,
    labels=[0, 1],
    display_labels=["Non-fraud", "Faud"],
    cmap="Blues",
)
display.ax_.set_title("Fraud Dectation on the Test Set")
display.figure_.savefig("confusion_matrix.png", dpi=150, bbox_inches="tight")
plt.close(display.figure_)
# Now we create the function for the Gradio
def fraud(transaction_type, amount):
    columns = scaler.feature_names_in_
    selected_type = f"type_{transaction_type}"

    x = np.array([
        amount if column == "amount"
        else int(column == selected_type)
        for column in columns
    ])
    x = pd.DataFrame(x.reshape(1, -1), columns=columns)
    x = scaler.transform(x)
    prediction = model.predict(x)
    return str(prediction[0])

# We now create the Gradio interface
outputs = gr.Textbox()
app = gr.Interface(
    fn=fraud,
    inputs=[
        gr.Dropdown(
            choices=transaction_types,
            value=transaction_types[0],
            label="transaction type",
        ), gr.Number(value=0, label="Transaction amount"),
    ],
    outputs=outputs,
    description="Financial Fraud Dectation. 1 means fraud and 0 means non-fraud."
)

# Here, we launch the Gradio web app with a shareable link
app.launch(share=True)