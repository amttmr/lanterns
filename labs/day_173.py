required = 8
for applied in [7, 8, 10]:
    print("replica" if applied >= required else "primary")
