
import json
import csv

def json_to_csv():
    file_name = input("Enter file name or path:").strip("")
    out_file = input("Enter output csv file name").strip("")
    try:
        with open(file_name,'r',encoding="utf-8") as f:
            data = json.load(f)
            if not data:
                print("Empty json file")
                return
            field_name = list(data[0].keys())
        with open(out_file,"w",newline="",encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file,fieldnames=field_name)
            writer.writeheader()
            writer.writerows(data)
        print(f"json file is converted as {out_file}")
    except FileNotFoundError:
        print("File not found check the path ")
    except json.JSONDecodeError:
        print("invalid json file format")
    except Exception as e:
        print(f"error {e}")
        
        