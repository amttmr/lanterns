# workshops/intent.py
import argparse
import unittest
from math import isclose

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

EXAMPLES = {
    "loans": ["renew books", "borrow books", "books due"],
    "hours": ["desk open", "desk hours", "desk close"],
    "devices": ["laptop loan", "laptop charger", "laptop repair"],
    "other": ["campus map", "campus parking", "campus food"],
}


def train(alpha=0.25):
    texts, labels = [], []
    for label, phrases in EXAMPLES.items():
        for phrase in phrases:
            texts.append(phrase)
            labels.append(label)
    model = Pipeline([
        ("words", TfidfVectorizer()),
        ("model", LogisticRegression(alpha=alpha, max_iter=500)),
    ])
    return model.fit(texts, labels)


def route(model, question, threshold=0.45):
    if not 0 <= threshold <= 1:
        raise ValueError("threshold must be between zero and one")
    row = model.named_steps["words"].transform([question])
    if row.nnz == 0:
        return None, 0.0
    scores = model.predict_proba([question])[0]
    best = float(max(scores))
    leaders = [name for name, p in zip(model.classes_, scores, strict=True)
               if isclose(float(p), best, abs_tol=1e-8)]
    if len(leaders) != 1 or best < threshold:
        return None, best
    return str(leaders[0]), best


class IntentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = train()

    def test_examples(self):
        for label, phrases in EXAMPLES.items():
            for phrase in phrases:
                with self.subTest(phrase=phrase):
                    self.assertEqual(route(self.model, phrase)[0], label)

    def test_unknown(self):
        self.assertEqual(route(self.model, "quasar nebula"), (None, 0.0))
        self.assertEqual(route(self.model, "   "), (None, 0.0))

    def test_cutoff(self):
        self.assertIsNone(route(self.model, "desk open", 1.0)[0])
        with self.assertRaises(ValueError):
            route(self.model, "desk open", -1.0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--threshold", type=float, default=0.45)
    args = parser.parse_args()
    label, score = route(train(), args.question, args.threshold)
    print(label or "abstain", f"{score:.3f}")
