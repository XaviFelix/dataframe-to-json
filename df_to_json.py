import pandas as pd
import argparse
import json

#Parser
parser = argparse.ArgumentParser(description="Convert specific data from an excel file and turn it into a json file")
parser.add_argument("excel_file_path", help="Path to Excel file")
args = parser.parse_args()

# read excel
sheets = pd.read_excel(args.excel_file_path, sheet_name=None)

# get relevent data and turn inton json obejct
data = {}
for sheet in sheets:
    # specify the columns
    # main_df = sheets[sheet].loc[:, ['col_1', 'col_2', 'col_3', 'col_4', 'col_5']].copy()
    data[sheet] = json.loads(main_df.to_json(orient="records"))

with open("landing_page_data_structure.json", "w") as file:
    json.dump(data, file, indent=4)

print(json.dumps(data, indent=4))
