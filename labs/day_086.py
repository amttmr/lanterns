qrels = {"ana-books": {"north/LOAN/v2#0"},
         "ben-books": {"south/LOAN/v1#0"}, "ana-fees": set()}
print(sum(bool(ids) for ids in qrels.values()))
print(qrels["ana-books"] & qrels["ben-books"])
