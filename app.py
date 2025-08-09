import streamlit as st
import pandas as pd
import datetime

# Dummy prediction logic (replace with your Colab logic)
def run_prediction():
    today = datetime.date.today()
    pred_date = today + datetime.timedelta(days=14)
    data = []
    for i in range(20):
        ticker = f"STOCK{i+1}"
        current_price = 100 + i
        predicted_price = current_price * (1 + (0.05 if i==5 else 0.02))
        gain_pct = ((predicted_price - current_price) / current_price) * 100
        mape = abs(gain_pct) * 0.5  # dummy
        data.append([ticker, current_price, predicted_price, gain_pct, mape])
    df = pd.DataFrame(data, columns=["Stock", "Current Price", "Predicted Price", "Gain %", "MAPE"])
    return pred_date, df

st.title("📈 Stock Prediction Dashboard")

if st.button("Run Prediction"):
    pred_date, df = run_prediction()
    st.subheader(f"Predicted Prices for {pred_date.strftime('%Y-%m-%d')}")
    st.dataframe(df)
    top_stock = df.loc[df['Gain %'].idxmax()]
    st.markdown(f"**Top Predicted Gainer:** {top_stock['Stock']} (+{top_stock['Gain %']:.2f}%)")
