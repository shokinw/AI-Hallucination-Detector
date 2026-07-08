import streamlit as st

from src.pipeline import run_pipeline
from src.evaluation import evaluate_model


st.set_page_config(
    page_title="AI Hallucination Detector",
    page_icon="🤖",
    layout="wide"
)


# Sidebar

st.sidebar.title("🤖 HallucinationGuard AI")

st.sidebar.write(
    """
    An AI system that detects whether
    generated answers are factual or hallucinated.
    """
)

st.sidebar.divider()

st.sidebar.subheader("🛠 Tech Stack")

st.sidebar.write(
    """
    - Python
    - Hugging Face Transformers
    - BART-MNLI
    - Sentence-BERT
    - SpaCy
    - Streamlit
    """
)

st.sidebar.divider()

st.sidebar.write(
    "Built by Samridhi Sharma"
)


# Main Page

st.title("🤖 AI Hallucination Detector")

st.write(
    "Detect whether an AI-generated answer is factual, unsupported, or hallucinated."
)


st.divider()


col1, col2 = st.columns(2)


with col1:

    source_text = st.text_area(
        "📚 Source Information",
        height=200
    )


with col2:

    ai_answer = st.text_area(
        "🤖 AI Generated Answer",
        height=200
    )



if st.button("🔍 Detect Hallucination"):

    if source_text and ai_answer:


        result = run_pipeline(
            source_text,
            ai_answer
        )


        st.divider()

        st.subheader("📊 Detection Report")


        if result["risk"] == "HIGH":

            st.error(
                "❌ " + result["status"]
            )


        elif result["risk"] == "MEDIUM":

            st.warning(
                "⚠️ " + result["status"]
            )


        else:

            st.success(
                "✅ " + result["status"]
            )


        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "Risk Level",
                result["risk"]
            )


        with col2:

            st.metric(
                "Confidence",
                f"{result['confidence']*100:.2f}%"
            )


        with col3:

            st.metric(
                "Similarity",
                f"{float(result['semantic_similarity']):.3f}"
            )


        st.divider()


        st.write(
            "### Bias Detection"
        )


        st.write(
            "Detected:",
            result["bias_detected"]
        )


        st.write(
            "Bias Score:",
            f"{result['bias_score']:.3f}"
        )


        st.info(
            result["reason"]
        )


    else:

        st.warning(
            "Please enter both fields."
        )



st.divider()

st.subheader("📊 Model Performance")


if st.button("Show Model Metrics"):

    metrics = evaluate_model()


    col1, col2, col3, col4 = st.columns(4)


    col1.metric(
        "Accuracy",
        f"{metrics['accuracy']*100:.2f}%"
    )

    col2.metric(
        "Precision",
        f"{metrics['precision']*100:.2f}%"
    )

    col3.metric(
        "Recall",
        f"{metrics['recall']*100:.2f}%"
    )

    col4.metric(
        "F1 Score",
        f"{metrics['f1_score']*100:.2f}%"
    )