<h1 align="center">📧 Spam Email Detection using Machine Learning</h1>

<p align="center">
  A complete machine learning project that classifies emails as 
  <strong>Spam</strong> or <strong>Ham (Not Spam)</strong> using NLP and classical ML models.
  Includes a clean Streamlit web interface for real-time predictions.
</p>

<hr>

<h2>🚀 Features</h2>
<ul>
  <li>✔ Text cleaning & preprocessing</li>
  <li>✔ TF-IDF feature vectorization</li>
  <li>✔ Multiple ML models evaluated (NB, Logistic Regression, SVM)</li>
  <li>✔ Best model saved as <code>.pkl</code></li>
  <li>✔ User-friendly Streamlit app</li>
  <li>✔ Real-time email classification</li>
</ul>

<hr>

<h2>🛠 Tech Stack</h2>
<ul>
  <li><strong>Languages:</strong> Python</li>
  <li><strong>Libraries:</strong> Pandas, Scikit-Learn, NLTK, NumPy, Streamlit</li>
  <li><strong>Algorithms:</strong> Multinomial Naive Bayes, Logistic Regression, Linear SVM</li>
</ul>

<hr>

<h2>📊 Dataset</h2>
<p>
The dataset includes email messages labeled as:
</p>
<ul>
  <li><strong>Ham (0)</strong>: Not Spam</li>
  <li><strong>Spam (1)</strong>: Unwanted/Phishing messages</li>
</ul>

<hr>

<h2>🔄 Machine Learning Pipeline</h2>
<ol>
  <li>Load and explore the dataset</li>
  <li>Clean & preprocess text:
    <ul>
      <li>Lowercasing</li>
      <li>Remove HTML tags, URLs, emails</li>
      <li>Remove numbers & special characters</li>
      <li>Stopword removal</li>
      <li>Lemmatization</li>
    </ul>
  </li>
  <li>Train/Validation/Test split</li>
  <li>Convert text to numerical features with TF-IDF</li>
  <li>Train multiple ML models</li>
  <li>Evaluate using:
    <ul>
      <li>Accuracy</li>
      <li>Precision</li>
      <li>Recall</li>
      <li>F1 Score</li>
      <li>Confusion Matrix</li>
    </ul>
  </li>
  <li>Select the best model</li>
  <li>Save model and TF-IDF vectorizer</li>
  <li>Deploy with Streamlit</li>
</ol>

<hr>

<h2>🧠 Final Model</h2>
<p>
The best-performing model after evaluation:
<br>
<strong>&lt;Your Best Model Here&gt;</strong>
</p>

<hr>

<h2>📁 Project Structure</h2>

<pre>
spam_app/
│── app.py                 # Streamlit UI
│── spam_model.pkl         # Final trained model
│── tfidf_vectorizer.pkl   # TF-IDF vectorizer
│── utils.py               # Text cleaning functions
│── requirements.txt       # Dependencies
│── README.md              # Project documentation
</pre>

<hr>

<h2>▶️ Running the Streamlit App</h2>
<p>Inside your virtual environment:</p>

<pre>
pip install -r requirements.txt
python -m streamlit run app.py
</pre>

<hr>

<h2>✨ Future Improvements</h2>
<ul>
  <li>Improve UI styling</li>
  <li>Add model confidence scores</li>
  <li>Support file uploads</li>
  <li>Deploy to Streamlit Cloud or Heroku</li>
</ul>

<hr>

<p align="center">
  Built with ❤️ using Machine Learning & Streamlit
</p>
