import pandas as pd


med_frail_excel_file = "./source/med_failr_icd.xlsx"
excel_tabs = pd.read_excel(med_frail_excel_file, sheet_name=None)
