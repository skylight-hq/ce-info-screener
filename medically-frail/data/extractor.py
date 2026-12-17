import pandas as pd


med_frail_excel_file = "./source/med_frail_icd.xlsx"
excel_tabs = pd.read_excel(med_frail_excel_file, sheet_name=None)


for tab_name, data in excel_tabs.items():
    result_file_name = f"{tab_name}.json"

    data.to_json(f"./result/{result_file_name}", orient="records", indent=4)
    print(f"Saved: {result_file_name}")
