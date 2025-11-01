# 🚗 Electric Vehicle ETL Pipeline

This project is a simple **ETL (Extract – Transform – Load)** pipeline built with **Python, Pandas, and SQLite**.

It takes raw Electric Vehicle population data (CSV), cleans it, and loads it into a database (`database.db`) so you can query it with SQL.

---

## ✅ Project Structure

```
etl_project/
├── data/
│   └── Electric_Vehicle_Population_Data.csv   # Raw dataset
├── database.db                                # Created after running ETL
├── etl.py                                     # Main ETL script
├── processed/                                 # (Optional) cleaned files
├── .venv/                                     # Virtual environment (name may differ)
└── README.md
```

---

## ✅ What This Project Does

| Step        | Description |
|-------------|-------------|
| **Extract** | Reads the Electric Vehicle dataset from CSV using Pandas |
| **Transform** | Cleans the data: selects useful columns, renames columns to snake_case, fixes data types, removes duplicates |
| **Load** | Saves the cleaned data into a local **SQLite database (`database.db`)** inside a table called **`ev_vehicles`** |

---

## ✅ How to Run

### 1) Open Terminal in Project Folder
```powershell
cd etl_project
```

### 2) Activate Virtual Environment (Windows PowerShell)
```powershell
.env\Scriptsctivate
```

> If your environment folder is named `.venv`, use:
```powershell
.\.venv\Scriptsctivate
```

### 3) Run the ETL
```powershell
python etl.py ".\data\Electric_Vehicle_Population_Data.csv"
```

After it runs, you should see a file named **`database.db`** in the project folder.

---

## ✅ View the Database in VS Code

1. Install the **SQLite** extension (e.g., “SQLite” by alexcvzz or “SQLite Viewer”).  
2. Right‑click `database.db` → **Open Database**.  
3. Open the table **`ev_vehicles`**.  
4. Try a quick query:

```sql
SELECT make, model, model_year, electric_vehicle_type
FROM ev_vehicles
ORDER BY model_year DESC
LIMIT 10;
```

---

## ✅ Common Tips

- If the script can’t find your file, check the path and spelling:
  ```powershell
  Get-ChildItem .\data | Select-Object Name, Length
  ```
- If your CSV is very large, Pandas may show warnings; they’re safe to ignore for now.
- If your file is **Excel (.xlsx)**, change `pd.read_csv` to `pd.read_excel` in `etl.py`.

---

## ✅ Tech Used

- **Python** — main language  
- **Pandas** — reading and cleaning CSV data  
- **SQLite** — simple file‑based database  
- **VS Code** — editor

---

## ✅ Next Ideas

- Filter by make (e.g., only Tesla).
- Export cleaned data to **Parquet** or **Excel**.
- Add logging and error handling.
- Schedule the job to run daily with **Task Scheduler** or **Airflow**.
- Load into a cloud warehouse (Redshift, Snowflake, BigQuery).

---

## ✍️ Author

Built by **Brenden** (with ChatGPT’s help 😊) for learning data engineering basics.
