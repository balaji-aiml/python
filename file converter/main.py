import csv_to_json as ctj
import img_to_pdf as i
import json_to_csv as c
import jpeg_to_png as p



def main():
    while True:
        print("/n 1. csv to json")
        print("/n 2. json to csv")
        print("/n 3. image to pdf")
        print("/n 4. xml to json")
        print("/n 5. jpeg to png")
        print("/n 6. Exit")
        a = int(input("Enter your choice:"))
        if a==1:
            ctj.csv_to_json()
        if a==2:
            c.json_to_csv()
        if a==3:
            i.img_to_pdf()
        if a==4:
            p.jpeg_to_png()
        if a==5:
            return
        else:
            print("Enter a valid choice")
            