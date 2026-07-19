import pandas as pd

def profile_dataframe(df: pd.DataFrame) -> dict:
    """Generate an automated data-quality profile for any dataframe."""
    profile = {
        "shape": {"rows": len(df), "columns": len(df.columns)},
        "columns": [],
        "duplicate_rows": int(df.duplicated().sum()),
        "total_missing_cells": int(df.isnull().sum().sum()),
    }

    for col in df.columns:
        col_data = df[col]
        col_info = {
            "name": col,
            "dtype": str(col_data.dtype),
            "missing_count": int(col_data.isnull().sum()),
            "missing_pct": round(100 * col_data.isnull().sum() / len(df), 1),
            "unique_values": int(col_data.nunique()),
        }
        if pd.api.types.is_numeric_dtype(col_data):
            col_info["min"] = float(col_data.min()) if col_data.notna().any() else None
            col_info["max"] = float(col_data.max()) if col_data.notna().any() else None
            col_info["mean"] = round(float(col_data.mean()), 2) if col_data.notna().any() else None
        profile["columns"].append(col_info)

    return profile

if __name__ == "__main__":
    # quick manual test
    import json
    test_df = pd.DataFrame({
        "name": ["Alice", "Bob", None, "Alice"],
        "age": [25, None, 30, 25],
        "city": ["Delhi", "Mumbai", "delhi", "Delhi"]
    })
    result = profile_dataframe(test_df)
    print(json.dumps(result, indent=2))