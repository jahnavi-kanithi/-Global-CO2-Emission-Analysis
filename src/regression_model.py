
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_absolute_error, r2_score


def train_regression_models(country_data):

    country_data = country_data.sort_values('year').copy()

    # --------------------------------------------------
    # TESTING DATA SPLIT: 1990-2020 TRAIN, 2021-2025 TEST
    # --------------------------------------------------

    train_data = country_data[
        (country_data['year'] >= 1990) &
        (country_data['year'] <= 2025)
    ]

    test_data = country_data[
        (country_data['year'] >= 1990) &
        (country_data['year'] <= 2025)
    ]

    X_train = train_data[['year']]
    y_train = train_data['co2']

    X_test = test_data[['year']]
    y_test = test_data['co2']

    # --------------------------------------------------
    # LINEAR REGRESSION - TESTING
    # --------------------------------------------------

    linear_test_model = LinearRegression()

    linear_test_model.fit(X_train, y_train)

    linear_test_predictions = linear_test_model.predict(X_test)

    # --------------------------------------------------
    # POLYNOMIAL DEGREE 2 - TESTING
    # --------------------------------------------------

    poly2_test = PolynomialFeatures(degree=2)

    X_train_poly2 = poly2_test.fit_transform(X_train)
    X_test_poly2 = poly2_test.transform(X_test)

    poly2_test_model = LinearRegression()

    poly2_test_model.fit(X_train_poly2, y_train)

    poly2_test_predictions = poly2_test_model.predict(X_test_poly2)

    # --------------------------------------------------
    # POLYNOMIAL DEGREE 3 - TESTING
    # --------------------------------------------------

    poly3_test = PolynomialFeatures(degree=3)

    X_train_poly3 = poly3_test.fit_transform(X_train)
    X_test_poly3 = poly3_test.transform(X_test)

    poly3_test_model = LinearRegression()

    poly3_test_model.fit(X_train_poly3, y_train)

    poly3_test_predictions = poly3_test_model.predict(X_test_poly3)

    # --------------------------------------------------
    # EVALUATION ON UNSEEN DATA
    # --------------------------------------------------

    # Linear Regression
    linear_mae = mean_absolute_error(
        y_test, linear_test_predictions
    )

    linear_r2 = r2_score(
        y_test, linear_test_predictions
    )

    # Polynomial Degree 2
    poly2_mae = mean_absolute_error(
        y_test, poly2_test_predictions
    )

    poly2_r2 = r2_score(
        y_test, poly2_test_predictions
    )

    # Polynomial Degree 3
    poly3_mae = mean_absolute_error(
        y_test, poly3_test_predictions
    )

    poly3_r2 = r2_score(
        y_test, poly3_test_predictions
    )

    # --------------------------------------------------
    # FINAL MODELS - TRAIN ON ALL DATA FROM 1990 ONWARDS
    # --------------------------------------------------

    final_data = country_data[
        country_data['year'] >= 1990
    ].copy()

    X = final_data[['year']]
    y = final_data['co2']

    # Final Linear Regression
    linear_model = LinearRegression()

    linear_model.fit(X, y)

    # Final Polynomial Degree 2
    poly2 = PolynomialFeatures(degree=2)

    X_poly2 = poly2.fit_transform(X)

    poly2_model = LinearRegression()

    poly2_model.fit(X_poly2, y)

    # Final Polynomial Degree 3
    poly3 = PolynomialFeatures(degree=3)

    X_poly3 = poly3.fit_transform(X)

    poly3_model = LinearRegression()

    poly3_model.fit(X_poly3, y)

    # --------------------------------------------------
    # RETURN ALL MODELS AND EVALUATION RESULTS
    # --------------------------------------------------

    return {
        "linear_model": linear_model,

        "poly2_model": poly2_model,
        "poly3_model": poly3_model,

        "poly2_transformer": poly2,
        "poly3_transformer": poly3,

        "linear_mae": linear_mae,
        "linear_r2": linear_r2,

        "poly2_mae": poly2_mae,
        "poly2_r2": poly2_r2,

        "poly3_mae": poly3_mae,
        "poly3_r2": poly3_r2
    }
