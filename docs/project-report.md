# Email Spam Detector – Project Report

## 1. Project Overview

## 2. System Architecture and Workflow

The Email Spam Detector follows a machine learning workflow:

1. Input: The user provides labelled email data.
2. Preprocessing: The email text is prepared for machine learning.
3. Feature Extraction: TF-IDF converts text into numerical features.
4. Model Training: Multinomial Naive Bayes learns patterns from the labelled emails.
5. Prediction: The trained model classifies new emails as Spam or Ham.
6. Model Storage: Joblib saves the trained model for later use.

## 3. Dataset Description

The project uses a labelled CSV dataset named sample_emails.csv.

The dataset contains two columns:

- label: Identifies an email as spam or ham.
- text: Contains the actual email message.

The dataset is used to train and evaluate the machine learning model.

Labels:
- Spam: Unwanted or potentially malicious email.
- Ham: Normal or legitimate email.

## 4. Implementation Details

The project is implemented using Python and machine learning libraries.

Main components:

- Pandas: Loads and handles the CSV dataset.
- Scikit-learn: Provides machine learning algorithms and text processing.
- TF-IDF Vectorizer: Converts email text into numerical features.
- Multinomial Naive Bayes: Classifies emails as spam or ham.
- Joblib: Saves and loads the trained machine learning model.

The main application logic is implemented in spam_detector.py.

## 5. Model Training Process
The model is trained using the labelled email dataset.

Training workflow:

1. Load the sample_emails.csv dataset.
2. Separate email text and labels.
3. Convert email text into numerical features using TF-IDF.
4. Train the Multinomial Naive Bayes classifier.
5. Save the trained model using Joblib.
6. Reuse the saved model for future predictions.

The trained model is stored locally in the models folder.

## 6. Testing and Results
The spam detection system was tested using different email messages.

Test cases:

1. Spam email: An urgent message asking the user to verify their password.
2. Ham email: A normal message about a scheduled meeting.
3. Threshold testing: Tested predictions using a higher confidence threshold.
4. File-based testing: Tested email content provided through a text file.

The system predicts whether an email is Spam or Ham based on the trained model.

## 7. Model Evaluation
=== Evaluation on held-out test set ===
              precision    recall  f1-score   support

         ham       1.00      0.75      0.86         8
        spam       0.78      1.00      0.88         7

    accuracy                           0.87        15
   macro avg       0.89      0.88      0.87        15
weighted avg       0.90      0.87      0.87        15

Confusion matrix (rows = actual, cols = predicted)
             pred ham  pred spam
actual ham          6          2
actual spam         0          7

Meaning of terms --

Precision ->	Out of all emails predicted as spam, how many were actually spam.
Recall ->	Out of all actual spam emails, how many the model successfully detected.
F1-score ->	A combined score that balances precision and recall.
Support ->	Total number of actual samples for each class in the test dataset.
Accuracy ->	Percentage of all test emails classified correctly.
Macro average ->	Average of the scores for spam and ham, treating both classes equally.
Weighted average ->	Average of the scores, giving more weight to the class with more samples.
Confusion matrix ->	A table showing correct and incorrect predictions for each class.

## 8. Limitations

The current Email Spam Detector has some limitations:

1. Small Dataset: The model uses only 60 sample emails.
2. False Positives: Some legitimate emails may be classified as spam.
3. Text-Based Detection: The model primarily analyzes email text.
4. No Live Email Integration: It does not connect directly to Gmail or Outlook.
5. Limited Detection: It does not independently verify URLs, attachments, or email sender authenticity.
6. Generalization: The model may not perform reliably on new, real-world email data.

These limitations can be reduced by using larger and more diverse datasets and adding advanced security checks.

## 9. Security Considerations
The project follows basic security practices:

1. Local Processing: Email data is processed locally on the computer.
2. No Email Access: The application does not access personal email accounts.
3. No Data Upload: Email content is not automatically uploaded to external servers.
4. Input Awareness: Suspicious email text should be treated carefully.
5. Model Safety: Only trusted machine learning model files should be loaded.
6. Dependency Safety: Python packages should be installed from trusted sources.

The tool is intended for educational purposes and should not replace professional email security solutions.

## 10. Learning Outcomes

During this project, I learned:

1. Basic concepts of machine learning and text classification.
2. How to load and process datasets using Pandas.
3. How TF-IDF converts text into numerical features.
4. How the Multinomial Naive Bayes algorithm classifies emails.
5. How to train, test, and evaluate a machine learning model.
6. How to use precision, recall, F1-score, and a confusion matrix.
7. How to build and test a Python command-line application.
8. How machine learning can support email threat detection.

## 11. Future Improvements

The project can be improved in the future by:

1. Using a larger and more diverse email dataset.
2. Adding phishing URL detection.
3. Analyzing email sender information and headers.
4. Adding attachment analysis.
5. Comparing different machine learning algorithms.
6. Developing a web-based user interface.
7. Integrating the system with email security monitoring tools.
8. Improving detection accuracy and reducing false positives.

## 12. Conclusion

This project demonstrates how machine learning can be used to classify emails as spam or legitimate (ham).

Using TF-IDF and Multinomial Naive Bayes, the system achieved 87% accuracy on a held-out test dataset of 15 emails.

The project helped me understand text classification, model training, evaluation metrics, and the role of machine 
learning in email threat detection.

This project is an educational foundation for further learning in cybersecurity and SOC operations.