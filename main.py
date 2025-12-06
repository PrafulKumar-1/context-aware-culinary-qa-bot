import nltk
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

class CulinaryQABot:
    def __init__(self, recipe_text):
        self.recipe_text = recipe_text
        self.sentences = nltk.sent_tokenize(recipe_text)
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.tfidf_vectorizer = TfidfVectorizer(tokenizer=self.tokenize_and_lemmatize, stop_words=self.stop_words)
        self.tfidf_matrix = self.tfidf_vectorizer.fit_transform(self.sentences)

    def tokenize_and_lemmatize(self, text):
        tokens = word_tokenize(text.lower())
        tokens = [token for token in tokens if re.match(r'\w+', token)]
        lemmatized_tokens = [self.lemmatizer.lemmatize(token) for token in tokens]
        return lemmatized_tokens

    def answer_question(self, question):
        question_tfidf = self.tfidf_vectorizer.transform([question])
        cosine_similarities = cosine_similarity(question_tfidf, self.tfidf_matrix)
        index = cosine_similarities.argmax()
        return self.sentences[index]

# Example Usage:
recipe = """
Ingredients:
1 cup all-purpose flour
1 teaspoon baking powder
1/2 teaspoon salt
3/4 cup granulated sugar
1/3 cup vegetable oil
1 large egg
1/2 cup milk
1 teaspoon vanilla extract

Instructions:
1. Preheat oven to 350 degrees F (175 degrees C).
2. In a large bowl, whisk together the flour, baking powder, and salt.
3. In a separate bowl, whisk together the sugar, oil, egg, milk, and vanilla extract.
4. Add the wet ingredients to the dry ingredients and mix until just combined.
5. Pour batter into a greased and floured 9-inch cake pan.
6. Bake for 30-35 minutes, or until a wooden skewer inserted into the center comes out clean.
7. Let cool in the pan for 10 minutes before inverting onto a wire rack to cool completely.
"""

qa_bot = CulinaryQABot(recipe)

question1 = "What temperature should I preheat the oven to?"
answer1 = qa_bot.answer_question(question1)
print(f"Question: {question1}\nAnswer: {answer1}\n")

question2 = "How long should I bake the cake?"
answer2 = qa_bot.answer_question(question2)
print(f"Question: {question2}\nAnswer: {answer2}\n")

question3 = "What are the dry ingredients?"
answer3 = qa_bot.answer_question(question3)
print(f"Question: {question3}\nAnswer: {answer3}\n")