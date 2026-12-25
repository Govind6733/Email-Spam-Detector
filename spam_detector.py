"""
Simple Email Spam Detector
--------------------------
Train a TF-IDF + Naive Bayes classifier on labelled emails, evaluate it,
and classify new messages from the command line.

Usage:
    python spam_detector.py train --data data/sample_emails.csv
    python spam_detector.py predict "You won a free prize, click here!"
    python spam_detector.py predict --file suspicious_email.txt
"""
import argparse
import re
import sys
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

MODEL_PATH = Path("models/spam_model.joblib")
URL_RE = re.compile(r"https?://\S+|www\.\S+", re.I)


def load_data(path):
    """Load a CSV with 'label' (spam/ham) and 'text' columns."""
    df = pd.read_csv(path)
    missing = {"label", "text"} - set(df.columns)
    if missing:
        sys.exit(f"CSV is missing columns: {missing}")
    df = df.dropna(subset=["label", "text"])
    df["label"] = df["label"].str.strip().str.lower()
    return df


def build_pipeline():
    return Pipeline([
        ("tfidf", TfidfVectorizer(lowercase=True, stop_words="english",
                                  ngram_range=(1, 2), sublinear_tf=True)),
        ("clf", MultinomialNB(alpha=0.5)),
    ])


def train(args):
    df = load_data(args.data)
    print(f"Loaded {len(df)} emails: {df['label'].value_counts().to_dict()}")
    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["label"], test_size=0.25, random_state=42,
        stratify=df["label"])

    model = build_pipeline().fit(X_train, y_train)
    preds = model.predict(X_test)

    print("\n=== Evaluation on held-out test set ===")
    print(classification_report(y_test, preds, zero_division=0))
    labels = ["ham", "spam"]
    cm = confusion_matrix(y_test, preds, labels=labels)
    print("Confusion matrix (rows = actual, cols = predicted)")
    print(pd.DataFrame(cm, index=[f"actual {l}" for l in labels],
                       columns=[f"pred {l}" for l in labels]))

    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"\nModel saved to {MODEL_PATH}")


def red_flags(text):
    """Simple rule-based indicators an analyst would also look for."""
    flags = []
    if URL_RE.search(text):
        flags.append("contains a link")
    letters = [c for c in text if c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.3:
        flags.append("excessive capital letters")
    if text.count("!") >= 3:
        flags.append("multiple exclamation marks")
    if re.search(r"\b(urgent|immediately|act now|final notice|expires)\b", text, re.I):
        flags.append("urgency language")
    if re.search(r"\b(password|verify|login|account|bank|credit card)\b", text, re.I):
        flags.append("asks for credentials / account info")
    return flags


def top_spam_words(model, text, n=5):
    """Words in this email that push the model toward 'spam'."""
    tfidf, clf = model.named_steps["tfidf"], model.named_steps["clf"]
    vec = tfidf.transform([text])
    names = tfidf.get_feature_names_out()
    spam_idx = list(clf.classes_).index("spam")
    ham_idx = list(clf.classes_).index("ham")
    weights = clf.feature_log_prob_[spam_idx] - clf.feature_log_prob_[ham_idx]
    scored = [(names[i], weights[i]) for i in vec.nonzero()[1] if weights[i] > 0]
    return [w for w, _ in sorted(scored, key=lambda x: -x[1])[:n]]


def predict(args):
    if not MODEL_PATH.exists():
        sys.exit("No trained model found. Run: python spam_detector.py train")
    text = Path(args.file).read_text(errors="ignore") if args.file else args.text
    if not text:
        sys.exit("Provide email text or --file")

    model = joblib.load(MODEL_PATH)
    proba = dict(zip(model.classes_, model.predict_proba([text])[0]))
    label = "SPAM" if proba["spam"] >= args.threshold else "HAM (not spam)"

    print(f"Verdict:    {label}")
    print(f"Spam score: {proba['spam']:.1%}")
    words = top_spam_words(model, text)
    if words:
        print(f"Suspicious words: {', '.join(words)}")
    flags = red_flags(text)
    print("Red flags:  " + ("; ".join(flags) if flags else "none"))


def main():
    p = argparse.ArgumentParser(description="Simple email spam detector")
    sub = p.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("train", help="train and evaluate a model")
    t.add_argument("--data", default="data/sample_emails.csv")
    t.set_defaults(func=train)

    q = sub.add_parser("predict", help="classify an email")
    q.add_argument("text", nargs="?", help="email text")
    q.add_argument("--file", help="read email text from a file")
    q.add_argument("--threshold", type=float, default=0.5,
                   help="spam probability cutoff (default 0.5)")
    q.set_defaults(func=predict)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
