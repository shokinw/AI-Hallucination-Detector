from datasets import load_dataset
import pandas as pd


# Load dataset
halueval = load_dataset("pminervini/HaluEval", "qa")


data = halueval["data"]


print(len(data))
processed_data = []


for item in data:

    # Correct answer example
    processed_data.append({
        "source_text": item["knowledge"],
        "generated_text": item["right_answer"],
        "label": 0
    })


    # Hallucinated answer example
    processed_data.append({
        "source_text": item["knowledge"],
        "generated_text": item["hallucinated_answer"],
        "label": 1
    })


print(len(processed_data))

df = pd.DataFrame(processed_data)

df.to_csv(
    "data/processed/hallucination_dataset.csv",
    index=False
)

print(df.head())