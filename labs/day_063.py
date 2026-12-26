inputs, outputs, rank = 128, 64, 4
full = inputs * outputs
adapter = rank * (inputs + outputs)
print(full, adapter)
print(f"{100 * adapter / full:.2f}%")
