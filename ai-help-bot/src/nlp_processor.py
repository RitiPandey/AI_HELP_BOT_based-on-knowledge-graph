import spacy, nltk
from nltk.corpus import stopwords
nltk.download('punkt'); nltk.download('stopwords')

nlp = spacy.load("en_core_web_sm")
STOP_WORDS = set(stopwords.words("english"))

def preprocess(text: str):
    doc = nlp(text.lower())
    tokens = [t.lemma_ for t in doc if t.text not in STOP_WORDS and t.is_alpha]
    return tokens
