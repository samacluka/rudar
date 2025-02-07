import nltk
from nltk.corpus import stopwords

import spacy
import pytextrank # ensure its installed - because its added to the nlp pipeline below

from app.config import Config

def get_nlp_pipeline():
    try:
        nlp = spacy.load("en_core_web_sm")
    except OSError:
        import os
        os.system("python -m spacy download en_core_web_sm")
        nlp = spacy.load("en_core_web_sm")
    
    if "textrank" not in nlp.pipe_names:
        nlp.add_pipe("textrank", last=True)
        
    nlp.max_length = Config.NLP_MAX_LENGTH
    
    return nlp

def download_punkt():
    nltk.data.path.append(Config.NLTK_DIRECTORY)
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        print("Downloading NLTK punkt...")
        nltk.download('punkt')
    else:
        print("NLTK punkt already downloaded.")

def download_stopwords():
    nltk.data.path.append(Config.NLTK_DIRECTORY)
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        print("Downloading NLTK stopwords...")
        nltk.download('stopwords')
    else:
        print("NLTK stopwords already downloaded.")

def get_stopwords():
    download_stopwords()
    return set(stopwords.words('english'))