import csv
from io import StringIO

data = 'id,question,label,gid\nq1,"Books, when due?",loans,g1\n'
row = next(csv.DictReader(StringIO(data)))
print(row["question"], row["label"])
