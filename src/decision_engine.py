def make_decision(nli_result, similarity_score, bias_result):

    # Default values
    status = "No Hallucination"
    risk = "LOW"

    # NLI says contradiction
    if nli_result["hallucination"]:

        if similarity_score < 0.60:
            status = "Hallucination Detected"
            risk = "HIGH"

        else:
            status = "Possible Hallucination"
            risk = "MEDIUM"

    # Increase risk if bias is high
    if bias_result["bias_score"] > 0.30:
        if risk == "LOW":
            risk = "MEDIUM"

    return {
        "status": status,
        "risk": risk
    }


# Test
if __name__ == "__main__":

    nli = {
        "hallucination": True,
        "confidence": 0.99
    }

    similarity = 0.45

    bias = {
        "bias_score": 0.20
    }

    print(make_decision(nli, similarity, bias))