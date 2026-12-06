Hello!

This was my internship project at SS Infotech, where I worked as an AI/ML Intern. It has been one of my best projects because I learned a lot throughout its development.

What you see here is the final implementation, but there is much more behind the scenes. I explored several approaches and experimented with different ideas that are not part of the final project. Although they weren't implemented, these experiments helped me strengthen my fundamentals and understand which approaches worked and which didn't for this particular project.

There are still many improvements and features to add, and I'm actively working on them. I'll be pushing more updates to GitHub soon.

**A lot more is coming!**


# AI Intelligent Customer Churn Prediction & Analytics Platform

The AI Intelligent Customer Churn Prediction & Analytics Platform is a machine learning-based application designed to predict customer churn and generate meaningful business insights. It uses an XGBoost classification model to identify customers who are likely to discontinue services.

The platform integrates a Flask REST API for model predictions with an interactive Streamlit dashboard, enabling users to analyze customer data, obtain churn predictions, and support data-driven business decisions.

## Key Features

- **Customer Churn Prediction:** Predicts the likelihood of customer churn using an XGBoost machine learning model.
- **Interactive Dashboard:** Provides a Streamlit-based interface for customer data analysis.
- **AI-Powered Predictions:** Generates predictions through a Flask REST API.
- **Customer Insights:** Helps identify churn patterns and understand customer behavior.
- **Data Visualization:** Presents customer analytics through interactive visualizations.
- **Model Integration:** Integrates the trained ML model with the application for real-time predictions.

## Project Architecture and Workflow

The project follows a client-server architecture integrating Streamlit, Flask, and a trained XGBoost machine learning model.

### Architecture

1. **Frontend (Streamlit):** Provides an interactive dashboard for users to explore customer data and request churn predictions.
2. **Backend (Flask):** Handles prediction requests through a REST API.
3. **Machine Learning Model (XGBoost):** Processes customer features and predicts churn probability.
4. **Data Processing:** Applies the required preprocessing and feature scaling before model prediction.
5. **Response Handling (JSON):** Returns prediction results from Flask to the Streamlit frontend.

### Workflow

Customer Data → Data Preprocessing → Streamlit Dashboard → Flask REST API → XGBoost Model → Churn Prediction → Dashboard Results

## Tech Stack

| Category | Technology |

| Programming Language | Python |
| Frontend | Streamlit |
| Backend | Flask |
| Machine Learning | XGBoost |
| Data Processing | Pandas, NumPy |
| Machine Learning Libraries | Scikit-learn |
| API Communication | REST API |
| Data Exchange | JSON |
| Model Serialization | Joblib |
| Development Environment | VS Code |
| Version Control | Git & GitHub |

## Technologies and Dependencies

The project uses the following Python libraries and dependencies:

| Library | Purpose |
|---|---|
| Flask | Backend development and REST API |
| Streamlit | Interactive frontend and dashboard |
| XGBoost | Customer churn prediction |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Scikit-learn | Data preprocessing and feature scaling |
| Joblib | Saving and loading the trained ML model |

### Requirements

- Python 3.x
- pip package manager
- Visual Studio Code
- Git

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sahilsoitkar/Customer-Churn-Prediction.git
```

### 2. Navigate to Project Directory

```bash
cd Customer-Churn-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Flask Backend

```bash
python app.py
```

### 7. Run Streamlit Frontend

Open another terminal and execute:

```bash
streamlit run frontend.py
```

The application will open in your default browser.

## Implementation Workflow

1. **Data Collection:** Loaded the Telco Customer Churn dataset for model development.
2. **Data Preprocessing:** Handled missing values, converted data types, encoded categorical variables, and applied feature scaling.
3. **Model Training:** Trained and evaluated multiple classification algorithms, including Logistic Regression, Decision Tree, and XGBoost.
4. **Model Selection:** Selected XGBoost as the prediction model and saved it using Joblib.
5. **Backend Development:** Developed a Flask REST API to load the trained model and process prediction requests.
6. **Frontend Development:** Built an interactive Streamlit dashboard for customer analytics and churn predictions.
7. **Integration:** Connected the Streamlit frontend with the Flask backend using JSON-based API communication.

## Deployment

The application is currently designed to run locally using Visual Studio Code.

- **Frontend:** Streamlit dashboard.
- **Backend:** Flask REST API.
- **Model:** Pre-trained XGBoost model loaded using Joblib.
- **Execution:** Frontend and backend run as separate processes and communicate through HTTP requests.

### Local Access

- Streamlit: `http://localhost:8501`
- Flask API: `http://127.0.0.1:5000`

## Future Improvements

- **Cloud Deployment:** Deploy the application on a cloud platform for wider accessibility.
- **Advanced ML Models:** Experiment with advanced machine learning algorithms to improve prediction performance.
- **Real-Time Data Integration:** Integrate live customer data for continuous churn monitoring.
- **Enhanced Analytics:** Introduce advanced dashboards and detailed business intelligence reports.
- **Customer Retention Strategies:** Provide AI-driven recommendations to help businesses reduce customer churn.
- **User Authentication:** Implement secure login and role-based access control.

## Author

**Sahil Soitkar**

B.Tech in Artificial Intelligence | 2026 Graduate

- GitHub: https://github.com/Sahilsoitkar
- LinkedIn: Add your LinkedIn profile URL here

Interested in Artificial Intelligence, Machine Learning, Python Development, and building intelligent software solutions.