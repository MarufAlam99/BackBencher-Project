1. Import:
- Sklearn, numpy, panda, spacy, tensorflow, joblib, pickle, tfidfVectorizer, matplotlib, seaborn

2. Approaches:

- Loading Test Dataset
- Data cleaning (lowercase, stopwords remove, removing unnecessary signs)
- Data Splitting for train test
- Vectorizing using TF-IDF (naive bayes and Logistic Regression) before training.

- Optional: Trained CNN model using (Conv1D, GlobalMaxPooling1D, Relu activation)
- Lastly Saving all three model in pkl(Naive bayes, Logistic regression) and keras h5 (CNN)

3. Results:

- Accuracy, Precision, Recall, f1-score, support and confusion matrix (For all 3 models)

4. Checking Sentiment:

A script of python has shared as Sentiment_Test.py . You can copy paste or type any bad/good review after running the script. Press enter to see the sentiment prediction for all 3 models. It will show positive(1) and Negative(0) as prediction result.

5. System Info:

Ubuntu LTS 24.07 , python 3.12.3, Vscode

please ensure you have necessary module imported on your vscode environment.
