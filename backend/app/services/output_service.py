"""Service to store temporary query results and stream them for download."""
import pandas as pd, uuid, json
from pathlib import Path
from ..config import TMP_DIR, TEMPLATE_DIR

class OutputService:
    def store_temp(self, df: pd.DataFrame) -> str:
        """Store DataFrame as CSV and Excel, return a UUID result_id."""
        result_id = uuid.uuid4().hex
        csv_path = TMP_DIR / f"{result_id}.csv"
        xlsx_path = TMP_DIR / f"{result_id}.xlsx"

        # Write CSV
        df.to_csv(csv_path, index=False)

        # Write Excel – include raw data sheet and a simple MoM summary sheet
        with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
            df.to_excel(writer, sheet_name="RawData", index=False)
            # MoM summary: group by month of a date column (assuming a column named 'run_date')
            if "run_date" in df.columns:
                mom = (
                    df.assign(month=lambda x: pd.to_datetime(x["run_date"]).dt.to_period("M"))
                    .groupby("month")
                    .agg(
                        loan_cnt=(lambda y: y.nunique()),
                        disbursement_amt=("amount_proposed_now", "sum"),
                        aum_amt=("aum", "sum"),
                        writeoff_cnt=("wo_amt", "sum"),
                    )
                    .reset_index()
                )
                mom.to_excel(writer, sheet_name="MoM_Summary", index=False)
        return result_id

    def stream_file(self, result_id: str, fmt: str) -> Path:
        """Return a Path object pointing at the requested result file."""
        path = TMP_DIR / f"{result_id}.{fmt}"
        if not path.exists():
            raise FileNotFoundError("Result file not found")
        return path
