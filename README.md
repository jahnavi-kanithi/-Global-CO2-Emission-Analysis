# 🌍 Global CO₂ Emissions & Climate Trend Explorer

## 👩‍💻 Project Author

**Name:** K Jahnavi  
**Roll Number:** 21  
ID NO : S230308
**Department:** B.Tech Artificial Intelligence and Machine Learning

## 🔗 Live Dashboard

[Open Global CO₂ Emissions & Climate Trend Explorer](https://kvwovxu7unoyy2e246xnae.streamlit.app/)

---

## 1. Project Overview

This project focuses on exploring global CO₂ emissions and related economic indicators using data science techniques. It analyzes emission trends across countries, studies the relationship between CO₂ emissions and GDP, applies regression models and develops an interactive dashboard for country comparison and emission projections.

## 2. Problem Statement

Clean country-level emissions and GDP series, fit linear/polynomial growth curves, and build an interactive Streamlit country-comparison and emission-projection dashboard.

## 3. Objectives

- Collect and organize country-level CO₂ emission and GDP data.
- Clean and preprocess the dataset.
- Explore emission trends across countries and years.
- Analyze the relationship between CO₂ emissions and GDP.
- Apply Linear and Polynomial Regression models.
- Compare emission patterns across selected countries.
- Generate emission projections using regression models.
- Build an interactive Streamlit dashboard.

## 4. Dataset

- **Dataset Name:** CO₂ and Greenhouse Gas Emissions
- **Dataset Source:** Our World in Data (OWID)
- **Dataset Link:** [OWID CO₂ Dataset](https://catalog.ourworldindata.org/emissions/owid_co2/owid_co2.csv)

The dataset contains country-wise and year-wise information related to CO₂ emissions, GDP, population and other greenhouse gas indicators.

### Data Dictionary

| Variable | Description |
|---|---|
| Country | Country or region name |
| Year | Year of observation |
| CO₂ | Carbon dioxide emissions |
| CO₂ per capita | Carbon dioxide emissions per person |
| Population | Total population |
| GDP | Gross Domestic Product |
| Methane | Methane emissions |
| Nitrous oxide | Nitrous oxide emissions |
| Total GHG | Total greenhouse gas emissions |

## 5. Data Cleaning and Preprocessing

- Inspected the dataset and selected relevant columns.
- Checked missing values in important variables.
- Handled missing data and prepared the dataset for analysis.
- Organized the data for country-wise and year-wise analysis.
- Prepared the dataset for EDA and regression modeling.
- Saved the cleaned dataset for further analysis.

## 6. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Jupyter Notebook
- Git
- GitHub

   ## 7. Project Structure

    Global-CO2-Emission-Analysis/
    │
    ├── data/
    │   ├── owid_co2.csv
    │   └── cleaned_co2.csv
    │
    ├── notebooks/
    │   ├── Data Cleaning
    │   ├── EDA Analysis
    │   ├── Feature Engineering
    │   └── Regression Analysis
    │
    ├── src/
    │   ├── dashboard.py
    │   └── regression_model.py
    │
    ├── images/
    │   └── Visualization screenshots
    │
    ├── docs/
    │   ├── Project Documentation
    │   └── Project Presentation (PPT)
    │
    ├── requirements.txt
    └── README.md

## 8. Exploratory Data Analysis (EDA)

EDA was performed to understand emission trends, distributions and relationships between different variables.

- CO₂ emission trends over time.
- Country-wise emission comparisons.
- GDP and CO₂ relationship analysis.
- Historical emission patterns.
- Analysis of methane, nitrous oxide and total greenhouse gas emissions.

### Visualizations

Visualization screenshots are available in the `images/` folder.

## 9. Machine Learning Models

The following regression models were applied:

- **Linear Regression:** Models the linear relationship between year and CO₂ emissions.
- **Polynomial Regression Degree 2:** Captures curved patterns in the data.
- **Polynomial Regression Degree 3:** Models more complex nonlinear trends.

### Model Evaluation Metrics

- **MAE (Mean Absolute Error):** Measures the average absolute difference between actual and predicted values.
- **RMSE (Root Mean Squared Error):** Measures the magnitude of prediction errors.
- **R² Score:** Measures how well the model explains the variation in the target variable.

### Model Comparison – India

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 299.19 | 319.52 | -1.386 |
| Polynomial Degree 2 | 139.40 | 149.09 | 0.480 |
| Polynomial Degree 3 | 88.08 | 94.05 | 0.793 |

Among the evaluated models for India, Polynomial Regression Degree 3 achieved the lowest MAE and RMSE and the highest R² score.

## 10. Interactive Dashboard

An interactive dashboard was developed using Streamlit.

### Dashboard Features

- Interactive country selection.
- Country-wise emission statistics.
- Historical CO₂ emission visualization.
- GDP trend visualization.
- GDP vs CO₂ scatter plot.
- Temperature-change indicator.
- Country comparison.
- Methane emission visualization.
- Nitrous oxide emission visualization.
- Total greenhouse gas visualization.
- Regression model selection.
- Future emission projections.
- Downloadable CSV data.

## 11. Results, Limitations and Future Scope

### Results and Insights

- CO₂ emission patterns vary across countries and over time.
- GDP and CO₂ emissions show different patterns across countries.
- Regression models were used to explore historical emission trends.
- Polynomial Regression Degree 3 performed better among the evaluated models for India.

### Limitations

- Predictions are based on historical data.
- Future emissions may be influenced by economic, environmental and policy changes.
- Regression models do not consider every factor influencing emissions.
- Long-term projections should be interpreted cautiously.

### Future Scope

- Include additional environmental and economic variables.
- Explore advanced machine learning models.
- Improve long-term emission forecasting.
- Enhance dashboard interactivity.
- Expand country-wise comparative analysis.

## 12. Installation and Setup

### Clone the Repository

    git clone https://github.com/jahnavi-kanithi/Global-CO2-Emission-Analysis.git

    cd Global-CO2-Emission-Analysis

### Install Dependencies

    pip install -r requirements.txt

### Run the Dashboard

    streamlit run src/dashboard.py

## 📚 References

- [Our World in Data – CO₂ and Greenhouse Gas Emissions](https://github.com/owid/co2-data)
- [Python Documentation](https://docs.python.org/3/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

*Academic Data Science and Machine Learning Project.*
