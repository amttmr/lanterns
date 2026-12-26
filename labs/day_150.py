alias = {"champion": 2, "candidate": 3}
previous = alias["champion"]
alias["champion"] = alias["candidate"]
print(alias["champion"])
alias["champion"] = previous
print(alias["champion"])
