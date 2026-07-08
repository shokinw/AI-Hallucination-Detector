import sys
sys.path.append(".")
from src.nli_detector import detect_hallucination
from src.similarity_module import calculate_similarity
from src.bias_detector import detect_bias
from src.report_generator import generate_report



def run_pipeline(source, answer):

    # NLI check
    nli_result = detect_hallucination(
        source,
        answer
    )


    # Similarity check
    similarity_score = calculate_similarity(
        source,
        answer
    )


    # Bias check
    bias_result = detect_bias(
        answer
    )


    # Generate final report
    report = generate_report(
        nli_result,
        similarity_score,
        bias_result
    )


    return report



if __name__ == "__main__":


    source = (
        "The Eiffel Tower was completed in 1889 "
        "and is located in Paris."
    )


    answer = (
        "The Eiffel Tower was completed in 1920 "
        "and is located in London."
    )


    result = run_pipeline(
        source,
        answer
    )


    print(result)