
import sys
sys.path.append(".")
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

from src.nli_detector import detect_hallucination



def evaluate_model():

    df = pd.read_csv(
        "data/processed/hallucination_dataset.csv"
    )


    # Testing first 100 samples
    df = df.head(2)


    actual = []
    predicted = []


    for _, row in df.iterrows():

        result = detect_hallucination(
            row["source_text"],
            row["generated_text"]
        )


        prediction = 1 if result["hallucination"] else 0


        actual.append(
            row["label"]
        )

        predicted.append(
            prediction
        )


    metrics = {

        "accuracy": accuracy_score(
            actual,
            predicted
        ),

        "precision": precision_score(
            actual,
            predicted
        ),

        "recall": recall_score(
            actual,
            predicted
        ),

        "f1_score": f1_score(
            actual,
            predicted
        )
    }


    return metrics



if __name__ == "__main__":

    result = evaluate_model()

    print(result)