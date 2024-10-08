import nltk
from nltk.corpus import stopwords

def download_stopwords():
    nltk.data.path.append('/usr/share/nltk_data')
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