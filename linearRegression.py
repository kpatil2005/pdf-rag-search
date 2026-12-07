import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

st.title("Linear Regression Model")
st.header("Upload your dataset")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # Read the uploaded CSV file
    data = pd.read_csv(uploaded_file)
    st.write("Dataset Preview:")
    st.dataframe(data.head())

    st.header("Select Features and Target Variable")
    fig, ax = plt.subplots()
    ax.scatter(data["YearsExperience"], data["Salary"], color='blue')
    ax.set_xlabel('Years of Experience')
    ax.set_ylabel('Salary')
    ax.set_title('Years of Experience vs Salary')
    st.pyplot(fig)
    
    x = data[["YearsExperience"]]
    y = data["Salary"]
    
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
    
    regressor = LinearRegression()
    regressor.fit(x_train, y_train)
    st.success("Model Training Complete")
    
    st.header("Make Predictions")
    fig2, ax2 = plt.subplots()
    ax2.scatter(x_train, y_train, color='blue', label='Actual')
    ax2.plot(x_train, regressor.predict(x_train), color='red', label='Predicted')
    ax2.set_xlabel('Years of Experience')
    ax2.set_ylabel('Salary')
    ax2.legend()
    st.pyplot(fig2)
    
    # Predict salary for a given years of experience
    st.header("Predict Salary")
    ice_cream_sales = st.number_input("Enter Ice Cream Sales:", min_value=0.0, step=0.1)
if st.button("Predict"):
    predicted_salary = regressor.predict([[ice_cream_sales]])
    st.write(f"Predicted Salary: ${predicted_salary[0]:,.2f}")