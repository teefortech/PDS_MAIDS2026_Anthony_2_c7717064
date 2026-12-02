import numpy as np
import pandas as pd
import gradio as gr
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
import warnings
warnings.filterwarnings('ignore')

data = pd.read_csv('diabetes.csv')
print(data.head())
print(data.columns)

#Now we get our variables
x = data.drop(['Outcome'], axis=1)
y = data['Outcome']

#Now we split the data
x_train, x_test, y_train, y_test = train_test_split(x, y)

# To scale the data
scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

#instatiate  and train the model
model = MLPClassifier(max_iter=1000, alpha=1)
model.fit(x_train, y_train)
print("Model Accuracy on training set:", model.score(x_train, y_train))
print("Model Accuracy on Test Set:", model.score(x_test, y_test))

# Now create the function for Gradio

 #First we start with geting our columns
print(data.columns)

#Now we will create our function like this:
#create a function for gradio
def diabetes(Pregnancies, Glucose, Blood_Pressure, SkinThickness, Insulin,BMI,Diabetes_Pedigree, Age):
        x = np.array([Pregnancies,Glucose,Blood_Pressure,SkinThickness,Insulin,BMI,Diabetes_Pedigree,Age])
        prediction = model.predict(x.reshape(1, -1))
        return prediction

# Create our Gradio Interface
# Now we are going to create our Web App interface using Gradio:
outputs = gr.Textbox()
app = gr.Interface(fn=diabetes,
inputs=['number','number','number','number','number','number','number','number'],
outputs=outputs,description="This is a diabetes model")

# Launch the Gradio Web App
#To provide a shareable link
app.launch(share=True)

