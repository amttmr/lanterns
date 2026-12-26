def shape(record):
    return (isinstance(record, dict)
            and set(record) == {"citation", "text"}
            and all(type(x) is str and x.strip() for x in record.values()))

print(shape({"citation": "north/LOAN/v2#0", "text": "21 days"}))
print(shape({"text": "21 days"}))
