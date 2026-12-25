# Email Spam Detector

A small machine-learning project that classifies emails as **spam** or **ham** (legitimate).
It uses TF-IDF text features and a Naive Bayes classifier, and adds a few rule-based
"red flag" checks of the kind a SOC analyst looks for when triaging suspicious email.

## 1. Project goals
- Learn the basic workflow of a text-classification project: data → features → model → evaluation → use.
- Produce explainable output (why an email looks suspicious), not just a label.
- Keep everything small enough to read and understand in one sitting.

## 2. Project structure
```
spam-detector/
├── spam_detector.py        # training + prediction CLI
├── requirements.txt        # dependencies
├── data/
│   └── sample_emails.csv   # 60 labelled example emails (demo only)
├── models/
│   └── spam_model.joblib   # created after training
└── README.md
```

## 3. Setup
```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 4. Usage
**Train and evaluate**
```bash
python spam_detector.py train --data data/sample_emails.csv
```
**Classify an email**
```bash
python spam_detector.py predict "URGENT!!! Verify your password at http://secure-login.xyz"
python spam_detector.py predict --file suspicious_email.txt
python spam_detector.py predict "some text" --threshold 0.7   # stricter spam cutoff
```
Example output:
```
Verdict:    SPAM
Spam score: 81.6%
Suspicious words: account, verify, login, account suspended, http
Red flags:  contains a link; multiple exclamation marks; urgency language; asks for credentials / account info
```

## 5. How it works
1. **Load data**: a CSV with two columns, `label` (`spam` or `ham`) and `text`.
2. **Split**: 75% training, 25% testing (stratified so both classes appear in each).
3. **Vectorize** with TF-IDF: each email becomes a vector of word and word-pair
   (1–2 gram) weights, ignoring common English stop words. TF-IDF gives higher
   weight to words that are distinctive rather than common.
4. **Classify** with Multinomial Naive Bayes, which estimates how likely each word
   is under spam vs. ham and combines them into a spam probability.
5. **Evaluate** with precision, recall, F1 and a confusion matrix on the unseen test set.
6. **Explain**: lists the words pushing the score toward spam, plus rule-based flags
   (links, ALL CAPS, urgency language, credential requests).

## 6. Understanding the metrics
| Metric | Meaning |
|---|---|
| Precision (spam) | Of emails flagged as spam, how many really were spam |
| Recall (spam) | Of all real spam, how much was caught |
| False positive | Legitimate email wrongly flagged (annoying, can hide real mail) |
| False negative | Spam that slipped through (risk: phishing reaches the user) |

Raising `--threshold` reduces false positives but lets more spam through; lowering it does the opposite.

## 7. Results and limitations
On the bundled 60-email sample, the model scored about 87% accuracy on 15 test emails.
**That number is not reliable**: the dataset is tiny, so one email changes the result a lot.
Other limitations:
- Only analyses body text. It ignores headers (SPF/DKIM/DMARC, sender domain, Reply-To mismatch), attachments and URL reputation.
- Bag-of-words cannot understand context, so well-written phishing can score low.
- Spammers adapt, so models need retraining on fresh data.

## 8. Improving the project
1. **Use a real dataset** (same two-column format: `label`, `text`). Good free options:
   the *SMS Spam Collection* (UCI), the *Enron-Spam* dataset, or the *SpamAssassin Public Corpus*.
   Rename columns to `label` and `text`, then run `train --data your_file.csv`.
2. Compare models: add Logistic Regression or Linear SVM to the pipeline and compare F1 scores.
3. Use cross-validation (`cross_val_score`) instead of a single split.
4. Add header features: sender domain age, mismatched From/Reply-To, SPF/DKIM results.
5. Extract URLs and check them against a blocklist or a reputation service.
6. Wrap it in a small Flask/Streamlit app, or run it over a `.mbox`/`.eml` folder.

## 9. Ethics and safety
Only analyse emails you own or have permission to analyse. Never open links or attachments
from suspicious emails on a real machine; use a sandbox or VM.

## 10. Tech stack
Python 3.9+, scikit-learn, pandas, joblib.
