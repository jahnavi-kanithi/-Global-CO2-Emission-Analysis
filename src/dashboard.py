
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from regression_model import train_regression_models


st.set_page_config(page_title="CO2 Emission Explorer", layout="wide")

# Sidebar
st.sidebar.title("About the Project")

st.sidebar.info("""
Global CO2 Emission Analysis

This project analyzes historical CO2 emissions,
GDP trends and greenhouse gases.

Models used:
- Linear Regression
- Polynomial Regression

Developed as an AIML academic project.
""")

st.title("🌍 Global CO2 Emission Analysis")

st.markdown("""
This dashboard explores historical carbon dioxide (CO2) emissions,
greenhouse gas trends, economic indicators and future emission projections.

### Project Objectives
- Analyze historical CO2 emission trends.
- Compare emissions across countries.
- Explore the relationship between GDP and CO2 emissions.
- Analyze methane, nitrous oxide and total greenhouse gas emissions.
- Apply Linear and Polynomial Regression.
- Estimate future CO2 emissions.
""")

# Load data
df = pd.read_csv("data/cleaned_co2.csv")

# Country selection
countries = sorted(df['country'].unique())

selected_country = st.selectbox(
    "Search or Select a Country",
    countries,
    index=0
)

country_data = df[df['country'] == selected_country].copy()
country_data = country_data.sort_values('year')

# Key Statistics
st.subheader(f"Key Statistics - {selected_country}")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "CO2 Emissions",
        f"{country_data['co2'].iloc[-1]:,.2f} million tonnes"
    )

with col2:
    st.metric(
        "Population",
        f"{country_data['population'].iloc[-1]:,.0f} people"
    )

with col3:
    gdp_value = country_data['gdp'].iloc[-1]

    st.metric(
        "GDP (US$)",
        f"${gdp_value:,.0f}"
)

# Year Range Filter
min_year = int(country_data['year'].min())
max_year = int(country_data['year'].max())

selected_years = st.slider(
    "Select Year Range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

country_data = country_data[
    (country_data['year'] >= selected_years[0]) &
    (country_data['year'] <= selected_years[1])
].copy()

# Display country data
st.subheader(f"Data Table - {selected_country}")

# Display country data with units

display_data = country_data[
    ['year', 'population', 'gdp', 'co2',
     'co2_per_capita', 'total_ghg']
].rename(columns={
    'year': 'Year',
    'population': 'Population (people)',
    'gdp': 'GDP (US$)',
    'co2': 'CO2 (tonnes)',
    'co2_per_capita': 'CO2 per Capita (tonnes/person)',
    'total_ghg': 'Total GHG (tonnes CO2e)'
})

st.dataframe(
    display_data,
    use_container_width=True,
    hide_index=True
)
# Download Country Data
csv_data = country_data.to_csv(index=False)

st.download_button(
    label="Download Country Data as CSV",
    data=csv_data,
    file_name=f"{selected_country}_co2_data.csv",
    mime="text/csv"
)

# Historical graph
st.subheader(f"Historical CO2 Emissions - {selected_country}")

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(country_data['year'], country_data['co2'])

ax.set_xlabel("Year")
ax.set_ylabel("CO2 Emissions (Million Tonnes)")
ax.set_title(f"{selected_country} CO2 Emissions")
ax.grid(True)

st.pyplot(fig)

# --------------------------------------------------
# MODEL TRAINING AND COUNTRY-WISE MODEL SELECTION
# --------------------------------------------------

# Use data from 1990 onwards for model training and evaluation.
# This is independent of the dashboard's historical year slider.

model_data = df[df['country'] == selected_country].copy()
model_data = model_data[model_data['year'] >= 1990]
model_data = model_data.sort_values('year')

results = train_regression_models(model_data)

# --------------------------------------------------
# MODEL SELECTION
# --------------------------------------------------

model_scores = {
    "Linear Regression": results["linear_r2"],
    "Polynomial Degree 2": results["poly2_r2"],
    "Polynomial Degree 3": results["poly3_r2"]
}

model_mae = {
    "Linear Regression": results["linear_mae"],
    "Polynomial Degree 2": results["poly2_mae"],
    "Polynomial Degree 3": results["poly3_mae"]
}

best_r2 = max(model_scores.values())

if best_r2 > 0:

    best_model_name = max(
        model_scores,
        key=model_scores.get
    )

    selection_method = "Highest R² Score"

else:

    best_model_name = min(
        model_mae,
        key=model_mae.get
    )

    selection_method = "Lowest MAE"

# --------------------------------------------------
# GDP Trend
# --------------------------------------------------

st.subheader(f"GDP Trend - {selected_country}")

fig_gdp, ax_gdp = plt.subplots(figsize=(10, 5))

ax_gdp.plot(country_data['year'], country_data['gdp'])

ax_gdp.set_xlabel("Year")
ax_gdp.set_ylabel("GDP (US$)")
ax_gdp.set_title(f"{selected_country} GDP Over Time")
ax_gdp.grid(True)

st.pyplot(fig_gdp)

# --------------------------------------------------
# GDP vs CO2
# --------------------------------------------------

st.subheader(f"GDP vs CO2 Emissions - {selected_country}")

fig_scatter, ax_scatter = plt.subplots(figsize=(10, 5))

ax_scatter.scatter(
    country_data['gdp'],
    country_data['co2'],
    alpha=0.5
)

ax_scatter.set_xlabel("GDP (US$)")
ax_scatter.set_ylabel("CO2 Emissions (Million Tonnes)")
ax_scatter.set_title(f"{selected_country}: GDP vs CO2")
ax_scatter.grid(True)

st.pyplot(fig_scatter)

# --------------------------------------------------
# Temperature Change
# --------------------------------------------------

st.subheader(f"Temperature Change - {selected_country}")

fig_temp, ax_temp = plt.subplots(figsize=(10, 5))

ax_temp.plot(
    country_data['year'],
    country_data['temperature_change_from_ghg']
)

ax_temp.set_xlabel("Year")
ax_temp.set_ylabel("Temperature Change (°C)")
ax_temp.set_title(f"{selected_country} Temperature Change from GHG")
ax_temp.grid(True)

st.pyplot(fig_temp)

# --------------------------------------------------
# Country Comparison
# --------------------------------------------------

st.subheader("Country CO2 Emission Comparison")

selected_countries = st.multiselect(
    "Select countries to compare",
    countries,
    default=["India", "China", "United States"]
)

fig_compare, ax_compare = plt.subplots(figsize=(12, 6))

for country in selected_countries:

    country_compare_data = df[
        df['country'] == country
    ].sort_values('year')

    ax_compare.plot(
        country_compare_data['year'],
        country_compare_data['co2'],
        label=country
    )

ax_compare.set_xlabel("Year")
ax_compare.set_ylabel("CO2 Emissions (Million Tonnes)")
ax_compare.set_title("CO2 Emissions Comparison Between Countries")
ax_compare.legend()
ax_compare.grid(True)

st.pyplot(fig_compare)

# --------------------------------------------------
# Other Greenhouse Gas Analysis
# --------------------------------------------------

st.subheader(f"Other Greenhouse Gases - {selected_country}")

fig_ghg, axes = plt.subplots(3, 1, figsize=(12, 12))

axes[0].plot(country_data['year'], country_data['methane'])
axes[0].set_title("Methane Emissions")
axes[0].set_xlabel("Year")
axes[0].set_ylabel("Methane")
axes[0].grid(True)

axes[1].plot(country_data['year'], country_data['nitrous_oxide'])
axes[1].set_title("Nitrous Oxide Emissions")
axes[1].set_xlabel("Year")
axes[1].set_ylabel("Nitrous Oxide")
axes[1].grid(True)

axes[2].plot(country_data['year'], country_data['total_ghg'])
axes[2].set_title("Total Greenhouse Gas Emissions")
axes[2].set_xlabel("Year")
axes[2].set_ylabel("Total GHG")
axes[2].grid(True)

plt.tight_layout()
st.pyplot(fig_ghg)

# --------------------------------------------------
# MODEL EVALUATION
# --------------------------------------------------

st.subheader("Model Evaluation")

evaluation_data = pd.DataFrame({
    "Model": [
        "Linear Regression",
        "Polynomial Degree 2",
        "Polynomial Degree 3"
    ],
    "MAE": [
        results["linear_mae"],
        results["poly2_mae"],
        results["poly3_mae"]
    ],
    "R2 Score": [
        results["linear_r2"],
        results["poly2_r2"],
        results["poly3_r2"]
    ]
})

st.dataframe(
    evaluation_data.round(4),
    use_container_width=True,
    hide_index=True
)

# Selected model
st.subheader("Selected Model")

st.success(
    f"Best model for {selected_country}: {best_model_name}"
)

st.write("Testing R2 Score:", round(best_r2, 4))

if best_r2 < 0:

    st.warning(
        "All tested models have negative R2 scores. "
        "The selected model is the least poor among the three, "
        "but its testing performance is weak. "
        "Future projections should be interpreted cautiously."
    )

else:

    st.info(
        "The selected model has a positive testing R2 score. "
        "However, historical testing performance does not guarantee "
        "future prediction accuracy."
    )

# --------------------------------------------------
# FUTURE PREDICTIONS
# --------------------------------------------------

future_years = pd.DataFrame({
    "year": range(2026, 2036)
})

# Select the corresponding final model
if best_model_name == "Linear Regression":

    future_predictions_values = results[
        "linear_model"
    ].predict(future_years)

elif best_model_name == "Polynomial Degree 2":

    future_poly2 = results[
        "poly2_transformer"
    ].transform(future_years)

    future_predictions_values = results[
        "poly2_model"
    ].predict(future_poly2)

else:

    future_poly3 = results[
        "poly3_transformer"
    ].transform(future_years)

    future_predictions_values = results[
        "poly3_model"
    ].predict(future_poly3)

# Create future prediction table
future_predictions = pd.DataFrame({
    "Year": future_years["year"],
    "Predicted CO2": future_predictions_values
})

st.subheader(
    f"Future CO2 Emission Projections (2026–2035) - {selected_country}"
)

st.write("Model used:", best_model_name)

st.dataframe(
    future_predictions.round(2),
    use_container_width=True
)

# Future prediction graph
fig2, ax2 = plt.subplots(figsize=(10, 5))

ax2.plot(
    future_predictions["Year"],
    future_predictions["Predicted CO2"],
    marker="o",
    label=best_model_name
)

ax2.set_xlabel("Year")
ax2.set_ylabel("Predicted CO2 Emissions (Million Tonnes)")
ax2.set_title(
    f"Future CO2 Projections - {selected_country}"
)
ax2.legend()
ax2.grid(True)

st.pyplot(fig2)

# --------------------------------------------------
# PREDICTION DISCLAIMER
# --------------------------------------------------

st.info("""
Note: Future CO2 emission projections are estimates generated
using regression models trained on historical data from 1990 onwards.
The model is selected based on its testing performance for the
selected country. These projections are not actual measurements
and may differ from future real-world emission values.
""")
