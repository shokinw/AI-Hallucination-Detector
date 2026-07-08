import streamlit as st

from src.pipeline import run_pipeline
from src.evaluation import evaluate_model


st.set_page_config(
    page_title="AI Hallucination Detector",
    page_icon="🤖"
)


st.title("🤖 AI Hallucination Detector")

st.write(
    "Detect whether an AI-generated answer is factual, unsupported, or hallucinated."
)


source_text = st.text_area(
    "📚 Enter Source Information"
)


ai_answer = st.text_area(
    "🤖 Enter AI Generated Answer"
)



if st.button("🔍 Detect Hallucination"):

    if source_text and ai_answer:

        result = run_pipeline(
            source_text,
            ai_answer
        )


        st.divider()

        st.subheader("📊 Detection Report")


        # Status
        if result["status"] == "Hallucination Detected":

            st.error(
                "❌ Hallucination Detected"
            )

            risk = "HIGH"

        else:

            st.success(
                "✅ No Hallucination Detected"
            )

            risk = "LOW"



        st.write(
            "### Risk Level:",
            risk
        )


        st.write(
            "### Confidence:",
            f"{result['confidence']*100:.2f}%"
        )


        st.write(
            "### Semantic Similarity:",
            f"{float(result['semantic_similarity']):.3f}"
        )


        st.write(
            "### Bias Detected:",
            result["bias_detected"]
        )


        st.write(
            "### Bias Score:",
            f"{result['bias_score']:.3f}"
        )


        st.info(
            result["reason"]
        )


    else:

        st.warning(
            "Please enter both source text and AI answer."
        )
        
st.divider()

st.subheader("📊 Model Performance")


if st.button("Show Model Metrics"):

    metrics = evaluate_model()


    st.write(
        "Accuracy:",
        f"{metrics['accuracy']*100:.2f}%"
    )


    st.write(
        "Precision:",
        f"{metrics['precision']*100:.2f}%"
    )


    st.write(
        "Recall:",
        f"{metrics['recall']*100:.2f}%"
    )


    st.write(
        "F1 Score:",
        f"{metrics['f1_score']*100:.2f}%"
    )