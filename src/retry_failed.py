import time
import pandas as pd

from browser import Browser
from navigator import Navigator
from auditor import Auditor


def main():

    # ==========================================
    # GET STATE
    # ==========================================

    state = input("Enter State: ").strip().upper()

    report_file = f"reports/states/INEC_{state}_Audit.xlsx"

    df = pd.read_excel(report_file)

    failed = df[df["Loaded"] == "No"].copy()

    print(f"\nFound {len(failed)} failed wards.\n")

    if failed.empty:
        print("No failed wards found.")
        return

    # ==========================================
    # START BROWSER
    # ==========================================

    browser = Browser()
    driver = browser.launch()

    navigator = Navigator(driver)
    auditor = Auditor(driver)

    # ==========================================
    # RETRY FAILED WARDS
    # ==========================================

    for index, row in failed.iterrows():

        lga = row["LGA"]
        ward = row["Ward"]

        print("\n" + "=" * 60)
        print(f"State : {state}")
        print(f"LGA   : {lga}")
        print(f"Ward  : {ward}")

        for attempt in range(3):

            try:

                navigator.select_state(state)
                time.sleep(2)

                navigator.select_lga(lga)
                time.sleep(2)

                navigator.select_ward(ward)
                time.sleep(1)

                auditor.click_search()

                result = auditor.get_polling_unit_count()

                df.loc[index, "INEC PU Count"] = result
                df.loc[index, "Loaded"] = "Yes"
                df.loc[index, "Status"] = "OK"
                df.loc[index, "Remark"] = ""

                print(f"Recovered: {result}")

                break

            except Exception as e:

                print(f"Attempt {attempt + 1} failed.")

                if attempt < 2:

                    driver.refresh()

                    time.sleep(5)

                    navigator = Navigator(driver)
                    auditor = Auditor(driver)

                else:

                    df.loc[index, "Status"] = type(e).__name__
                    df.loc[index, "Remark"] = str(e)

                    print("FAILED")

    # ==========================================
    # SAVE UPDATED STATE REPORT
    # ==========================================

    df.to_excel(report_file, index=False)

    print("\nState report updated successfully.")

    browser.close()


if __name__ == "__main__":
    main()