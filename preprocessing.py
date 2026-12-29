
import numpy as np
import pandas as pd
def data_cleaning(df):
    
    # Only filter out closed stores during training (when Sales column is present)

    if "Sales" in df.columns:
        df = df[df["Open"] == 1]

    df["Date"] = pd.to_datetime(df["Date"])
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Day"] = df["Date"].dt.day
    df["WeekOfYear"] = df["Date"].dt.isocalendar().week.astype("Int64")
    df["IsWeekend"] = (df["DayOfWeek"] >= 6).astype(int)

    if "StateHoliday" in df.columns:
        df["StateHoliday"] = df["StateHoliday"].replace({0:"0","0":"0","a":"a","b":"b","c":"c"}).astype("category")

    CompetitionOpenSince = ["CompetitionOpenSinceYear","CompetitionOpenSinceMonth"]
    if all(col in df.columns for col in CompetitionOpenSince):
        df["CompetitionOpenSinceMissing"] = (
            df["CompetitionOpenSinceYear"].isna() |
            df["CompetitionOpenSinceMonth"].isna()
        ).astype(int)

        df["CompetitionOpenSinceYear"] = df["CompetitionOpenSinceYear"].fillna(df["Year"]).astype(int)
        df["CompetitionOpenSinceMonth"] = df["CompetitionOpenSinceMonth"].fillna(df["Month"]).astype(int)

        df["CompetitionOpenMonths"] = ((df["Year"] - df["CompetitionOpenSinceYear"]) * 12 + (df["Month"] - df["CompetitionOpenSinceMonth"])).clip(lower=0)

    prom2 = ["Promo2SinceWeek","Promo2SinceYear"]
    if all(col in df.columns for col in prom2):
         df["Prom2Missing"] = (
                    df["Promo2SinceWeek"].isna() |
                    df["Promo2SinceYear"].isna()
                ).astype(int)

         df["Promo2SinceWeek"] = df["Promo2SinceWeek"].fillna(1).astype(int)
         df["Promo2SinceYear"] = df["Promo2SinceYear"].fillna(df["Year"]).astype(int)

    if "CompetitionDistance" in df.columns:
        df["CompetitionDistance"] = pd.to_numeric(df["CompetitionDistance"], errors="coerce")
        df["CompetitionDistanceMissing"] = (
            df["CompetitionDistance"].isna().astype(int)
        )
        df["CompetitionDistance"] = (df["CompetitionDistance"].fillna(df["CompetitionDistance"].median())).astype(float)

    if "PromoInterval" in df.columns:
        df["PromoInterval"] = df["PromoInterval"].fillna("None").astype(str).str.strip()

    promo_start = pd.to_datetime(
        df["Promo2SinceYear"].astype(str) +
        "-W" +
        df["Promo2SinceWeek"].astype(str).str.zfill(2) +
        "-1",
        format="%G-W%V-%u",
        errors="coerce"
    )
    df["Promo2ActiveWeeks"] = (
        (df["Date"] - promo_start).dt.days // 7
    ).clip(lower=0)

    df.loc[df["Promo2"] == 0, "Promo2ActiveWeeks"] = 0

    if "Sales" in df.columns:
        df = df[df["Sales"].notna()]
        df = df[df["Sales"] >= 0]

    if "Open" in df.columns:
        df["Open"] = df["Open"].fillna(1).astype(int)

    return df






def data_preparation_inference(cleaned_df, scaler, encoder, feature_columns):
    """Modular helper to handle scaling, encoding, alignment, and selection."""
    X = cleaned_df.drop([c for c in ['Sales', 'Date', 'Customers', 'Store'] if c in cleaned_df.columns], axis=1, errors='ignore')

    numerical_cols = [col for col in [
        'CompetitionDistance', 'CompetitionOpenMonths', 'CompetitionOpenSinceMonth',
        'CompetitionOpenSinceYear', 'Promo2ActiveWeeks', 'Year', 'Month', 'Day',
        'WeekOfYear', 'Promo2SinceWeek', 'Promo2SinceYear'
    ] if col in X.columns]

    cat_cols = [col for col in ['StateHoliday', 'StoreType', 'Assortment', 'PromoInterval', 'DayOfWeek', 'Promo', 'Promo2'] if col in X.columns]

    # Transform numerical and categorical columns
    X[numerical_cols] = scaler.transform(X[numerical_cols])
    encoded_cols = list(encoder.get_feature_names_out(cat_cols))
    X[encoded_cols] = encoder.transform(X[cat_cols])
    
    X = X.drop(['Assortment', 'StoreType', 'PromoInterval', 'StateHoliday', 'DayOfWeek', 'Promo2'], axis=1, errors='ignore')
    X = X.reindex(columns=feature_columns, fill_value=0)
    return X