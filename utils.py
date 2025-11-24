import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download necessary NLTK data (run once)
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

# Prepare tools
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def clean_text(text):
    # 1. Lowercase
    text = text.lower()

    # 2. Remove HTML tags
    text = re.sub(r'<.*?>', ' ', text)

    # 3. Remove URLs
    text = re.sub(r'http\S+|www\.\S+', ' ', text)

    # 4. Remove email addresses
    text = re.sub(r'\S+@\S+\.\S+', ' ', text)

    # 5. Remove numbers
    text = re.sub(r'\d+', ' ', text)

    # 6. Remove special characters (keep only letters)
    text = re.sub(r'[^a-z\s]', ' ', text)

    # 7. Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    # 8. Tokenize
    tokens = text.split()

    # 9. Remove stopwords
    tokens = [word for word in tokens if word not in stop_words]

    # 10. Lemmatize
    tokens = [lemmatizer.lemmatize(word) for word in tokens]

    # 11. Join back into string
    return " ".join(tokens)
