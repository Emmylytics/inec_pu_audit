import pandas as pd

from browser import Browser
from navigator import Navigator
from auditor import Auditor
from config import REPORTS_DIR


def main():

    browser = Browser()
    driver = browser.launch()

    navigator = Navigator(driver)
    auditor = Auditor(driver)

    audit_results = []

    # ==================================================
    # STATE INPUT
    # ==================================================

    state = input("\nEnter State: ").strip().upper()

    print("\n" + "=" * 70)
    print(f"Processing State: {state}")
    print("=" * 70)

    driver.execute_script("window.scrollTo(0, 0);")

    navigator.select_state(state)

    lgas = navigator.get_lgas()

    print(f"\nFound {len(lgas)} LGAs.\n")

    # ==================================================
    # PROCESS EVERY LGA
    # ==================================================

    for lga in lgas:

        print("\n" + "=" * 60)
        print(f"Processing LGA: {lga}")
        print("=" * 60)

        driver.execute_script("window.scrollTo(0, 0);")

        # Retry LGA selection
        for attempt in range(3):

            try:
                navigator.select_lga(lga)
                break

            except Exception:

                print(f"Retry {attempt + 1}/3 while selecting LGA: {lga}")

                driver.refresh()

                navigator = Navigator(driver)
                auditor = Auditor(driver)

                navigator.select_state(state)

        else:

            print(f"Skipping LGA: {lga}")
            continue

        wards = navigator.get_wards()

        print(f"Found {len(wards)} wards.")

        # ==================================================
        # PROCESS EVERY WARD
        # ==================================================

        for ward in wards:

            print("-" * 50)
            print(f"Processing Ward: {ward}")

            driver.execute_script("window.scrollTo(0, 0);")

            try:

                navigator.select_ward(ward)

                auditor.click_search()

                print("Search clicked.")

                result = auditor.get_polling_unit_count()

                audit_results.append(
                    {
                        "State": state,
                        "LGA": lga,
                        "Ward": ward,
                        "INEC PU Count": result,
                        "Loaded": "Yes",
                        "Status": "OK",
                        "Remark": "",
                    }
                )

            except Exception as e:

                print(f"FAILED: {ward}")

                audit_results.append(
                    {
                        "State": state,
                        "LGA": lga,
                        "Ward": ward,
                        "INEC PU Count": None,
                        "Loaded": "No",
                        "Status": type(e).__name__,
                        "Remark": str(e),
                    }
                )

                continue

    # ==================================================
    # SAVE STATE REPORT
    # ==================================================

    df = pd.DataFrame(audit_results)

    # Create reports/states folder if it doesn't exist
    state_reports_dir = REPORTS_DIR / "states"
    state_reports_dir.mkdir(parents=True, exist_ok=True)

    report_file = state_reports_dir / f"INEC_{state}_Audit.xlsx"

    df.to_excel(
        report_file,
        index=False
    )

    print("\n" + "=" * 70)
    print("STATE AUDIT COMPLETED")
    print("=" * 70)
    print(f"State         : {state}")
    print(f"Wards Audited : {len(df)}")
    print(f"Loaded        : {(df['Loaded'] == 'Yes').sum()}")
    print(f"Failed        : {(df['Loaded'] == 'No').sum()}")
    print(f"Total PU      : {df['INEC PU Count'].fillna(0).sum():,.0f}")
    print(f"Saved To      : {report_file.resolve()}")
    print("=" * 70)

    input("\nPress ENTER to close the browser...")

    browser.close()


if __name__ == "__main__":
    main()