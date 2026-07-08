
import sys
sys.path.append(".")
import pandas as pd
from src.nli_detector import detect_hallucination
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


# Load processed dataset
df = pd.read_csv(
    "data/processed/hallucination_dataset.csv"
)


# Small test set (first 100 samples)
test_df = df.head(100)


actual_labels = []
predicted_labels = []


for index, row in test_df.iterrows():

    result = detect_hallucination(
        row["source_text"],
        row["generated_text"]
    )

    predicted = 1 if result["hallucination"] else 0

    actual_labels.append(row["label"])
    predicted_labels.append(predicted)



accuracy = accuracy_score(
    actual_labels,
    predicted_labels
)

precision = precision_score(
    actual_labels,
    predicted_labels
)

recall = recall_score(
    actual_labels,
    predicted_labels
)

f1 = f1_score(
    actual_labels,
    predicted_labels
)


print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1)