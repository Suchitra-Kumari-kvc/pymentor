import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

THRESHOLD = 0.30  # below this the bot admits it is not sure
WARN_BELOW = 0.50  # between the two numbers the answer is shown with a warning

def clean(text):
    """Lowercase and remove punctuation (text preprocessing step)."""
    return re.sub(r"[^a-z0-9\s]", " ", str(text).lower())

class DoubtBot:
    def __init__(self, csv_path="questions.csv"):
        self.df = pd.read_csv(csv_path)
        self.vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vec.fit_transform(self.df["question"].map(clean))

    def ask(self, query):
        """Return (answer, topic, score). answer is None if not confident."""
        q = self.vec.transform([clean(query)])
        scores = cosine_similarity(q, self.matrix)[0]
        best = scores.argmax()
        if scores[best] < THRESHOLD:
            return None, None, float(scores[best])
        row = self.df.iloc[best]
        return row["answer"], row["topic"], float(scores[best])
