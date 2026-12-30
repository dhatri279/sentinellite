import csv
with open('sample_logs.csv') as f:
    for row in csv.DictReader(f):
        print(row)
        