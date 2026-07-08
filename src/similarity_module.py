from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load Sentence-BERT model
similarity_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def calculate_similarity(source, answer):

    source_embedding = similarity_model.encode(
        source
    )

    answer_embedding = similarity_model.encode(
        answer
    )


    score = cosine_similarity(
        [source_embedding],
        [answer_embedding]
    )[0][0]


    return score



if __name__ == "__main__":

    source = "Python was created by Guido van Rossum."

    answer = "The Eiffel Tower is located in France."

    score = calculate_similarity(
        source,
        answer
    )

    print("Similarity Score:", score)