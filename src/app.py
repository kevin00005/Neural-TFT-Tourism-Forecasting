import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np
import joblib

# -----------------------------
# Load model
# -----------------------------
model = joblib.load("neuralprophet_model.pkl")

# -----------------------------
# Load Dataset Again
# -----------------------------
df = pd.read_csv("DataSet_Final.csv")

# Rebuild date
df['ds'] = pd.to_datetime(df['Year'].astype(str) + '-' + df['Month'].astype(str) + "-01")
df = df.rename(columns={'No_of_tourists': 'y'})

# Clean names EXACTLY like training
df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace(r'[^A-Za-z0-9_]+', '_', regex=True)

# Extract cleaned names
print("CLEAN TRAINING COLUMN NAMES:", df.columns.tolist())

# Correct regressor names used in model
regressors = [
    'CCPI_Index_value',
    'Exchange_rate_USD',
    'Covid_Impact',
    'Easter_Attack',
    'Economic_crisis',
    'Political_Crisis'
]

keep_cols = ['ds', 'y'] + regressors
df = df[[c for c in keep_cols if c in df.columns]]

train_df = df[df['ds'].dt.year < 2023].copy()

# -----------------------------
# Tkinter UI
# -----------------------------
root = tk.Tk()
root.title("NeuralProphet Forecast App")
root.geometry("700x520")

def predict():
    out.delete("1.0", tk.END)
    
    try:
        months = int(months_var.get())
        if months <= 0:
            raise ValueError
    except:
        messagebox.showerror("Error", "Enter a valid positive number!")
        return

    # Build future regressor dataframe
    future_regr = pd.DataFrame()
    start_date = train_df['ds'].max() + pd.offsets.MonthBegin(1)

    future_regr['ds'] = pd.date_range(start=start_date, periods=months, freq='MS')

    # Fill regressors
    for reg in regressors:
        if reg in train_df.columns:
            future_regr[reg] = train_df[reg].iloc[-1]

    # Generate full future dataframe
    future = model.make_future_dataframe(
        df=train_df,
        regressors_df=future_regr,
        periods=months,
        n_historic_predictions=False
    )

    forecast = model.predict(future)

    result = forecast[['ds', 'yhat1']].tail(months)

    out.insert(tk.END, "Month\tPredicted Tourists\n")
    out.insert(tk.END, "------------------------------------------\n")

    for _, r in result.iterrows():
        out.insert(tk.END, f"{r['ds'].strftime('%Y-%m')}\t{int(r['yhat1']):,}\n")


tk.Label(root, text="Enter months to forecast:", font=("Arial", 14)).pack(pady=10)
months_var = tk.StringVar()
tk.Entry(root, textvariable=months_var, width=10, font=("Arial", 14)).pack()

tk.Button(root, text="Predict", font=("Arial", 14), bg="green", fg="white",
          command=predict).pack(pady=10)

out = tk.Text(root, height=20, width=70)
out.pack()

root.mainloop()
