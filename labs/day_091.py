def clean(text):
    return " ".join(text.split())

def package(text):
    return {"question": text}

print(package(clean("  When   are books due? ")))
