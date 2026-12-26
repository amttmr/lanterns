from decimal import Decimal as D
tokens_in, tokens_out = 1500, 200
cost = (tokens_in * D("2") + tokens_out * D("8")) / 1_000_000
print(f"{cost:.4f}")
print("hold" if cost > D("0.004") else "pass")
