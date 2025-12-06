import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from keras import Sequential
from keras.src.layers import LSTM, Dense
from sales_services import get_all_sales_with_name

# Load and prepare data

# print("Data loaded successfully.", data)
# data = [
#     {"sale_date": "2023-06-26", "product_name": "Standing Desk", "quantity_sold": 18},
#     {"sale_date": "2023-06-26", "product_name": "Office Chair", "quantity_sold": 12},
#     {"sale_date": "2023-06-27", "product_name": "Standing Desk", "quantity_sold": 20},
#     {"sale_date": "2023-06-27", "product_name": "Office Chair", "quantity_sold": 15},
#     {"sale_date": "2023-06-28", "product_name": "Standing Desk", "quantity_sold": 25},
#     {"sale_date": "2023-06-28", "product_name": "Office Chair", "quantity_sold": 10},
#     {"sale_date": "2023-06-29", "product_name": "Standing Desk", "quantity_sold": 30},
#     {"sale_date": "2023-06-29", "product_name": "Office Chair", "quantity_sold": 20},
#     {"sale_date": "2023-06-30", "product_name": "Standing Desk", "quantity_sold": 35},
#     {"sale_date": "2023-06-30", "product_name": "Office Chair", "quantity_sold": 25},
#     {"sale_date": "2023-07-01", "product_name": "Standing Desk", "quantity_sold": 40},
#     {"sale_date": "2023-07-01", "product_name": "Office Chair", "quantity_sold": 30},
#     {"sale_date": "2023-07-02", "product_name": "Standing Desk", "quantity_sold": 45},
#     {"sale_date": "2023-07-02", "product_name": "Office Chair", "quantity_sold": 35},
#     {"sale_date": "2023-07-03", "product_name": "Standing Desk", "quantity_sold": 50},
#      {"sale_date": "2023-06-28", "product_name": "Office Chair", "quantity_sold": 10},
#     {"sale_date": "2023-06-29", "product_name": "Standing Desk", "quantity_sold": 30},
#     {"sale_date": "2023-06-29", "product_name": "Office Chair", "quantity_sold": 20},
#     {"sale_date": "2023-06-30", "product_name": "Standing Desk", "quantity_sold": 35},
#     {"sale_date": "2023-06-30", "product_name": "Office Chair", "quantity_sold": 25},
#     {"sale_date": "2023-07-01", "product_name": "Standing Desk", "quantity_sold": 40},
#     {"sale_date": "2023-07-01", "product_name": "Office Chair", "quantity_sold": 30},
#     {"sale_date": "2023-07-02", "product_name": "Standing Desk", "quantity_sold": 45},
#     {"sale_date": "2023-07-02", "product_name": "Office Chair", "quantity_sold": 35},
#     {"sale_date": "2023-07-03", "product_name": "Standing Desk", "quantity_sold": 50},
# ]
# df = data

# df = df.groupby('sale_date')['quantity_sold'].sum().reset_index()

# Normalize
# scaler = MinMaxScaler()
# df['quantity_scaled'] = scaler.fit_transform(df[['quantity_sold']])

# Create sequences
def create_sequences(data, window_size):
    X, y = [], []
    for i in range(len(data) - window_size):
        X.append(data[i : i + window_size])
        y.append(data[i + window_size])
    return np.array(X), np.array(y)


def predict_sales_per_product():
    """
    Predicts the next quantity sold for each product based on historical sales data.
    """
    # Normalize and predict for each product
    data = get_all_sales_with_name()
    df = pd.DataFrame(data)  # your JSON list
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    df = df.sort_values('sale_date')
    predictions = {}
    window_size = 5  # Reduced window size due to limited data
    scaler = MinMaxScaler()

    for product_name, product_data in df.groupby('product_name'):
        # Sort data by date
        product_data = product_data.sort_values('sale_date')

        # Normalize the quantity_sold for the current product
        product_data['quantity_scaled'] = scaler.fit_transform(product_data[['quantity_sold']])

        # Create sequences
        X, y = create_sequences(product_data['quantity_scaled'].values, window_size)
        
        if X.size == 0:
            print(f"Not enough data to create sequences for product: {product_name}")
            predictions[product_name] = None  # Or some other indicator
            continue
        X = X.reshape((X.shape[0], X.shape[1], 1))

        # Define model
        # model = Sequential([LSTM(32, activation='relu', input_shape=(window_size, 1)), Dense(1)])
        model = Sequential([
            Dense(30, activation='relu', input_shape=(window_size, 1)),  # Simpler model
            Dense(1)
        ])

        model.compile(optimizer='adam', loss='mse')

        # Train model
        model.fit(X, y, epochs=10, batch_size=4, verbose=1)

        # Forecast next value
        last_sequence = product_data['quantity_scaled'].values[-window_size:]
        forecast_input = last_sequence.reshape((1, window_size, 1))
        forecast = model.predict(forecast_input)

        # Inverse transform the forecasted value
        # predicted_quantity = scaler.inverse_transform(forecast)
        predicted_quantity = scaler.inverse_transform(forecast.reshape(-1, 1))
        predictions[product_name] = predicted_quantity[0][0]

    return predictions

def predict_sales_per_product_formatted():
    predicted_sales = predict_sales_per_product()
    if not isinstance(predicted_sales, dict):
        raise TypeError("Expected a dictionary from predict_sales_per_product(), but got a different type.")
    # Transform the dictionary into a list of dictionaries
    predicted_sales_list = [{"product_name": product, "predicted_quantity": float(quantity)} 
                            for product, quantity in predicted_sales.items()]
    
    return predicted_sales_list

def top_predicted_sales_formatted():
    predicted_sales = predict_sales_per_product()
    if not isinstance(predicted_sales, dict):
        raise TypeError("Expected a dictionary from predict_sales_per_product(), but got a different type.")
    
    top_predicted_sales = sorted(predicted_sales.items(), key=lambda x: x[1], reverse=True)[:10]
    formatted_top_sales = [{"product_name": product, "predicted_quantity": float(quantity)} 
                           for product, quantity in top_predicted_sales]
    return formatted_top_sales
