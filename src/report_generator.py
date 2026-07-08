def generate_report(
    nli_result,
    similarity_score,
    bias_result,
    decision
):

    report = {}

    # Hallucination status
    
        
    report["status"] = decision["status"]
    report["risk"] = decision["risk"]
    


    # Confidence
    report["confidence"] = nli_result["confidence"]


    # Similarity
    report["semantic_similarity"] = similarity_score


    # Bias
    report["bias_detected"] = bias_result["bias_detected"]

    report["bias_score"] = bias_result["bias_score"]


    # Reason
    if nli_result["hallucination"]:
        report["reason"] = (
            "Generated answer contradicts the source information."
        )
    else:
        report["reason"] = (
            "Generated answer is consistent with the source."
        )


    return report



# Testing
if __name__ == "__main__":

    nli = {
        "hallucination": True,
        "confidence": 0.99
    }


    similarity = 0.85


    bias = {
        "bias_detected": False,
        "bias_score": 0
    }


    decision = {
    "status": "Hallucination Detected",
    "risk": "HIGH"
}

    result = generate_report(
        nli,
        similarity,
        bias,
        decision
    )


    print(result)