import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

st.title("Polynomial Regression Model")
st.header("Upload your dataset")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # Read the uploaded CSV file
    data = pd.read_csv(uploaded_file)
    st.write("Dataset Preview:")
    st.dataframe(data.head())

    st.header("Select Features and Target Variable")

    fig, ax = plt.subplots()
    ax.scatter(data["Temperature_C"], data["Ice_Cream_Units_Sold"], color='blue')
    ax.set_xlabel('Temperature (°C)')
    ax.set_ylabel('Ice Cream Units Sold')
    ax.set_title('Temperature vs Ice Cream Sales')
    st.pyplot(fig)

    x = data[["Temperature_C"]]
    y = data["Ice_Cream_Units_Sold"]

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42
    )

    # Convert features into polynomial features
    poly = PolynomialFeatures(degree=2)
    x_train_poly = poly.fit_transform(x_train)
    x_test_poly = poly.transform(x_test)

    # Train Polynomial Regression Model
    regressor = LinearRegression()
    regressor.fit(x_train_poly, y_train)

    st.success("Model Training Complete")

    st.header("Make Predictions")

    fig2, ax2 = plt.subplots()

    ax2.scatter(x_train, y_train, color='blue', label='Actual')

    # Generate smooth curve
    x_curve = pd.DataFrame({
        "Temperature_C": sorted(x["Temperature_C"])
    })

    x_curve_poly = poly.transform(x_curve)

    ax2.plot(
        x_curve,
        regressor.predict(x_curve_poly),
        color='red',
        label='Polynomial Regression'
    )

    ax2.set_xlabel('Temperature (°C)')
    ax2.set_ylabel('Ice Cream Units Sold')
    ax2.legend()
    st.pyplot(fig2)

    # Predict ice cream sales
    st.header("Predict Ice Cream Sales")

    temperature = st.number_input(
        "Enter Temperature (°C):",
        min_value=0.0,
        step=0.1
    )

    if st.button("Predict"):
        input_data = pd.DataFrame({"Temperature_C": [temperature]})
        input_poly = poly.transform(input_data)

        predicted_sales = regressor.predict(input_poly)

        st.write(
            f"Predicted Ice Cream Units Sold: {predicted_sales[0]:.2f}"
        )