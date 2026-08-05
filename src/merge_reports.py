"""
====================================================
Merge State Audit Reports
====================================================
Combines all state audit reports into one
national audit report.
"""

from pathlib import Path

import pandas as pd


def main():

    reports_folder = Path("reports/states")

    report_files = sorted(
        reports_folder.glob("INEC_*_Audit.xlsx")
    )

    if not report_files:
        print("No state reports found.")
        return

    all_reports = []

    print("\nFound the following reports:\n")

    for file in report_files:

        print(f"✓ {file.name}")

        df = pd.read_excel(file)

        all_reports.append(df)

    national_df = pd.concat(
        all_reports,
        ignore_index=True
    )

    national_df.to_excel(
        "reports/INEC_Nigeria_Audit.xlsx",
        index=False
    )

    print("\n" + "=" * 60)
    print(f"States merged : {len(report_files)}")
    print(f"Total wards   : {len(national_df)}")
    print(f"Total PU Count: {national_df['INEC PU Count'].fillna(0).sum():,.0f}")
    print(f"Loaded        : {(national_df['Loaded'] == 'Yes').sum()}")
    print(f"Failed        : {(national_df['Loaded'] == 'No').sum()}")
    print("=" * 60)

    print("\nNational report created successfully.")


if __name__ == "__main__":
    main()