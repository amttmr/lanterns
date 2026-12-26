import argparse
import math
from functools import lru_cache

EMB = "sentence-transformers/all-MiniLM-L6-v2"
EMB_REV = "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"
LM = "HuggingFaceTB/SmolLM2-135M-Instruct"
LM_REV = "12fd25f77366fa6b3b4b768ec3050bf629380bac"
USERS = {"ana": ("north", "reader"), "ben": ("south", "reader"),
         "sam": ("north", "staff")}
ROWS = [
    ("north", "LOAN", 1, "public", False, "Standard books are due in 14 days."),
    ("north", "LOAN", 2, "public", True,
     "Standard books are due in 21 days. One renewal is allowed unless the book is on hold."),
    ("north", "HOURS", 1, "public", True, "The North desk opens at 09:00 on weekdays."),
    ("north", "DEVICE", 1, "public", True, "Loan laptops are due in 3 days."),
    ("north", "STAFF", 1, "staff", True, "Route damaged items to desk S4."),
    ("south", "LOAN", 1, "public", True, "Standard books are due in 7 days."),
]
BOOK = "When are standard books due?"
TASKS = {BOOK: ("LOAN", 0), "Can I renew a standard book?": ("LOAN", 1),
         "When are laptops due?": ("DEVICE", 0),
         "When does the North desk open on weekdays?": ("HOURS", 0),
         "Where do I route damaged items?": ("STAFF", 0)}

def visible(user):
    campus, role = USERS[user]
    return {f"{c}/{doc}/v{v}#0": (doc, body)
            for c, doc, v, acl, live, body in ROWS
            if live and c == campus and acl in ("public", role)}

def retrieve(question, docs):
    from sentence_transformers import SentenceTransformer
    encoder = SentenceTransformer(EMB, revision=EMB_REV, device="cpu")
    texts = [question] + [body for _, body in docs.values()]
    vectors = encoder.encode(texts, normalize_embeddings=True)
    scores = vectors[1:] @ vectors[0]
    if vectors.shape != (len(texts), 384) or not all(map(math.isfinite, scores)):
        raise ValueError("Invalid encoder result")
    ranked = sorted(zip(docs, scores), key=lambda pair: (-pair[1], pair[0]))
    print("ranking", [(key, round(float(s), 3)) for key, s in ranked])
    return [key for key, _ in ranked[:2]]

@lru_cache(maxsize=1)
def load_model():
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(LM, revision=LM_REV)
    model = AutoModelForCausalLM.from_pretrained(
        LM, revision=LM_REV, use_safetensors=True).float().eval()
    return tok, model

def draft(question, passage):
    import torch
    tok, model = load_model()
    message = f"Copy only the sentence that answers the question.\n{passage}\n{question}"
    inputs = tok.apply_chat_template([{"role": "user", "content": message}],
                                     tokenize=True, add_generation_prompt=True,
                                     return_dict=True, return_tensors="pt")
    with torch.inference_mode():
        result = model.generate(**inputs, do_sample=False, max_new_tokens=40)
    tail = result[0, inputs["input_ids"].shape[1]:]
    return tok.decode(tail, skip_special_tokens=True).strip()

def answer(question, docs, hits, generate=None):
    missing = "insufficient | no supported answer"
    if question not in TASKS:
        return missing
    wanted, index = TASKS[question]
    for key in hits:
        if key not in docs:
            continue
        doc, body = docs[key]
        if doc != wanted:
            continue
        parts = body.split(". ")
        if index >= len(parts):
            continue
        sentence = parts[index].removesuffix(".") + "."
        candidate = generate(question, body) if generate else None
        if candidate == sentence:
            return f"verified model | {candidate} [{key}]"
        mode = "extractive fallback" if generate else "extractive"
        return f"{mode} | {sentence} [{key}]"
    return missing

def check():
    docs = visible("ana")
    key = "north/LOAN/v2#0"
    assert set(docs) == {key, "north/HOURS/v1#0", "north/DEVICE/v1#0"}
    assert len(visible("sam")) == 4
    assert answer(BOOK, docs, ["south/LOAN/v1#0"]).startswith("insufficient")
    assert answer("What is the late fee?", docs, [key]).startswith("insufficient")
    south = visible("ben")
    assert answer("Can I renew a standard book?", south, list(south)).startswith("insufficient")
    wrong = lambda q, body: "Standard books are due in 7 days."
    result = answer(BOOK, docs, [key], wrong)
    assert result == f"extractive fallback | Standard books are due in 21 days. [{key}]"
    assert answer(BOOK, docs, [key], lambda q, b: b.split(". ")[0] + ".").startswith("verified model")
    print("7 checks passed")
    print(result)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--mode", choices=["dense", "rag"], default="dense")
    p.add_argument("--user", choices=USERS, default="ana")
    p.add_argument("--question", default=BOOK)
    args = p.parse_args()
    if args.check:
        check()
    else:
        docs = visible(args.user)
        hits = retrieve(args.question, docs)
        generator = draft if args.mode == "rag" else None
        print(answer(args.question, docs, hits, generator))
