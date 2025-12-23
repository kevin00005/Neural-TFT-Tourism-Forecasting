📊 Sri Lanka Tourism Demand Forecasting



An end-to-end data science project predicting monthly tourist arrivals in Sri Lanka using state-of-the-art Deep Learning models. This project compares NeuralProphet and Temporal Fusion Transformer (TFT) to handle complex seasonality and external shocks like COVID-19 and economic crises.



🚀 Project Highlights



Target: Forecast monthly tourist arrivals in Sri Lanka.



Models: NeuralProphet (Final Choice) and Temporal Fusion Transformer (TFT).



External Factors: Exchange Rates, CCPI Index, and binary indicators for Crisis events (COVID-19, Easter Attack, Economic/Political Crisis).



Deployment: Interactive dashboard built with Streamlit for real-time inference.



📂 Repository Structure



├── data/

│   └── dataset.csv             # Cleaned historical data

├── models/

│   └── neural\_prophet.pkl      # Serialized NeuralProphet model

├── notebooks/

│   ├── Neural\_prophet\_model.ipynb        # Model development \& Tuning

│   └── Temporal\_Fusion\_Transformer.ipynb # Deep Learning experimentation

├── app.py                      # Streamlit application for deployment

├── requirements.txt            # Project dependencies

└── README.md                   # Project documentation





🛠️ Technical Methodology



1\. Data \& Feature Engineering



Sources: Sri Lanka Tourism Development Authority (SLTDA) \& Central Bank of Sri Lanka (CBSL).



Preprocessing: Handled non-linear trends by incorporating lag features (t-1, t-3) and time-based features (Year, Month).



Crisis Indicators: Custom binary features for major socio-economic events to improve model robustness during anomalies.



2\. Modeling Strategy



NeuralProphet: Selected as the final model for deployment due to its interpretability and balance between traditional AR models and neural networks.



TFT: Explored for its ability to handle multiple time-dependent variables and provide attention-based insights.



3\. Evaluation Metrics



Models were rigorously tested on a 2023 hold-out set using:



MAE (Mean Absolute Error)



RMSE (Root Mean Squared Error)



MAPE (Mean Absolute Percentage Error)



💻 Deployment \& Usage



The model is served through a Streamlit app, allowing users to visualize future trends dynamically.



Run Locally:



Clone the repo:



git clone \[https://github.com/your-username/sri-lanka-tourism-forecast.git](https://github.com/your-username/sri-lanka-tourism-forecast.git)





Install requirements:



pip install -r requirements.txt





Launch the dashboard:



streamlit run app.py





🧰 Tech Stack



Languages: Python (Pandas, NumPy, Scikit-Learn)



Forecasting: NeuralProphet, PyTorch Forecasting



Deployment: Streamlit



Tools: Jupyter Notebook, Joblib



👨‍💻 Connect with Me



LinkedIn: Your Name



Email: \[Your Email]

