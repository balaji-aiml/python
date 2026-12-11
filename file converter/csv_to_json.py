import csv
import json

def csv_to_json():
    csv_file = input("Enter file name or path")
    try:
        with open(csv_file,mode='r',encoding='utf-8') as f:
            reader = csv.DictReader(f)
            data = list(reader)
        json_file = input("Enter name in which json file to save")
        with open(json_file,mode='w',encoding='utf-8') as f:
            json.dump(data,f,indent=4)
        print(f"json file created as {json_file}")
    except Exception as e:
        print(f"Error: {e}")
        
    