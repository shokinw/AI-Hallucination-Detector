import spacy


# Load NLP model
nlp = spacy.load("en_core_web_sm")


# Words that often indicate bias/opinion
bias_words = [
    "always",
    "never",
    "best",
    "worst",
    "terrible",
    "amazing",
    "better",
    "inferior",
    "superior",
    "bad",
    "good"
]


def detect_bias(text):

    doc = nlp(text.lower())

    found_words = []

    for token in doc:
        if token.text in bias_words:
            found_words.append(token.text)


    bias_score = len(found_words) / len(doc)


    return {
        "bias_detected": len(found_words) > 0,
        "bias_score": bias_score,
        "words_found": found_words
    }



# Test
if __name__ == "__main__":

    text = "This is the best and most amazing product."

    result = detect_bias(text)

    print(result)