from transformers import pipeline


nli_model = pipeline(
    "text-classification",
    model="facebook/bart-large-mnli"
)


def detect_hallucination(source, answer):

    result = nli_model(
        {
            "text": source,
            "text_pair": answer
        }
    )

    label = result["label"]
    score = result["score"]

    if label == "contradiction":
        return {
            "hallucination": True,
            "confidence": score
        }

    else:
        return {
            "hallucination": False,
            "confidence": score
        }