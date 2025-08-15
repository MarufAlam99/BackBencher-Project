1. Lib Imported:

- Sklearn, numpy, panda, spacy, tensorflow, joblib, pickle, tfidfVectorizer, matplotlib, seaborn

2. Approaches:

- Loading "Test" Dataset.
- Data cleaning (lowercase, stopwords remove, removing unnecessary signs)
- Data Splitting for train test
- Vectorizing using TF-IDF (naive bayes and Logistic Regression) before training.
- Optional: Trained CNN model using (Conv1D, GlobalMaxPooling1D, Relu activation)
- Lastly Saving all three model in pkl(Naive bayes, Logistic regression) and keras h5 (CNN)

3. Results:

- Accuracy
- Precision
- Recall
- f1-score
- support and confusion matrix (For all 3 models)

4. Checking Sentiment:

A script of python has shared as Sentiment_Test.py . In the output section, you can copy/paste or type any bad/good review after running the script. Press enter to see the sentiment prediction for all 3 models. It will show positive(1) and Negative(0) as prediction result. It works really fine with small reviews! If you don't wanna go in saving and downloading scripts from github bla bla, Than I would suggest to run the kaggle code from the beginning and directly check the sentiments at the very end. All these might take 15 min with T4 GPU from kaggle.

Colab- https://colab.research.google.com/drive/1vMmQ6U3fmOwwBmGLOJ6E_9PEH6AiGBp-?usp=sharing
Kaggle- https://www.kaggle.com/code/maruf99alam/backbencher-second-attempt

5. System Info:

- Ubuntu LTS 24.07 
- python 3.12.3
- Vscode
- Trained on (Colab+Kaggle).

[N.B. Please ensure you have necessary module imported on your vscode python environment (Tensorflow, Panda, pickle) or in Jupyter.]

Thank you,

Al Maruf Bin Alam
maruf99alam@gmail.com
Phn: 01533145889

