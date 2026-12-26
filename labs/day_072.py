pages = ["Weekday hours\r\n09:00", "  ", "Desk"]
for page, raw in enumerate(pages, 1):
    text = raw.replace("\r\n", "\n").strip()
    print(page, text.splitlines() or ["review"])
