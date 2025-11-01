import os, sys, sqlite3
import pandas as pd

DB_FILE = "database.db"
TABLE = "ev_vehicles"

def extract(csv_path: str) -> pd.DataFrame:
    print(f"✅ Extracting from: {csv_path}")
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Could not find file: {csv_path}")
    df = pd.read_csv(csv_path, low_memory=False)
    print(f"   Rows loaded: {len(df):,} | Columns: {len(df.columns)}")
    return df

def transform(df: pd.DataFrame) -> pd.DataFrame:
    print("✅ Transforming (light clean) ...")
    # Keep common EV columns if present
    keep_cols = [
        "VIN (1-10)","County","City","State","Postal Code",
        "Model Year","Make","Model",
        "Electric Vehicle Type",
        "Clean Alternative Fuel Vehicle (CAFV) Eligibility",
        "Electric Range","Base MSRP",
        "Legislative District","DOL Vehicle ID",
        "Vehicle Location","Electric Utility","2020 Census Tract"
    ]
    existing = [c for c in keep_cols if c in df.columns]
    if existing:
        df = df[existing].copy()

    # snake_case columns
    df.columns = (df.columns.str.strip().str.lower()
                  .str.replace(" ", "_").str.replace("(", "", regex=False)
                  .str.replace(")", "", regex=False).str.replace("-", "_"))

    # numeric coercions where it makes sense
    for col in ["model_year","electric_range","base_msrp","postal_code",
                "legislative_district","dol_vehicle_id","2020_census_tract"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # trim strings
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()

    # drop empties + dups
    df = df.dropna(how="all")
    if "vin_1_10" in df.columns:
        df = df.drop_duplicates(subset=["vin_1_10"])
    else:
        df = df.drop_duplicates()

    print(f"   Rows after clean: {len(df):,}")
    return df

def load(df: pd.DataFrame, db_path: str):
    print(f"✅ Loading into SQLite → {db_path}  table: {TABLE}")
    conn = sqlite3.connect(db_path)
    try:
        df.to_sql(TABLE, conn, if_exists="replace", index=False)
        cur = conn.cursor()
        for col in ["vin_1_10","model_year","make","model","city","state"]:
            if col in df.columns:
                cur.execute(f"CREATE INDEX IF NOT EXISTS idx_{TABLE}_{col} ON {TABLE}({col});")
        conn.commit()
    finally:
        conn.close()
    print("🎉 Load complete.")

def main():
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python etl.py <path_to_your_EV_csv>")
    csv_path = sys.argv[1]
    db_path = os.path.join(os.getcwd(), DB_FILE)

    df = extract(csv_path)
    df = transform(df)
    load(df, db_path)

    print("\n✅ ETL finished!")
    print(f"   Database: {db_path}")
    print(f"   Table:    {TABLE}")

if __name__ == "__main__":
    main()
