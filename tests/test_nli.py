import sys
sys.path.append(".")

from src.nli_detector import detect_hallucination


source = "The Eiffel Tower was completed in 1889."

answer = "The Eiffel Tower was completed in 1920."


result = detect_hallucination(source, answer)

print(result)