
import streamlit as st
import csv
import os
import pandas as pd

from modules.router import (
    process_question,
    select_model,
    extract_math_expression
)


st.set_page_config(
    page_title="NeuroRoute",
    page_icon="🧠",
    layout="wide"
)


def get_latest_log():

    log_file = "logs/neuro_route_logs.csv"

    if not os.path.exists(log_file):
        return None

    with open(log_file, "r", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if rows:
        return rows[-1]

    return None


st.title("🧠 NeuroRoute")
st.subheader("Intelligent Local LLM Routing System")

st.write(
    "An intelligent system that automatically selects "
    "the most suitable computational pathway based on "
    "question complexity."
)

st.divider()


question = st.text_area(
    "Enter your question:",
    placeholder="Example: Compare decision trees and random forests."
)


if st.button("Generate Answer", type="primary"):

    if question.strip():

        # Detect Python Calculator pathway
        math_expression = extract_math_expression(question)

        if math_expression:

            selected_pathway = "Python Calculator"
            complexity = "Tool Execution"
            score = "-"

        else:

            selected_pathway, fallback_model, complexity, score = (
                select_model(question)
            )

        # Display routing information
        st.subheader("Routing Information")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Complexity",
            str(complexity).upper()
        )

        col2.metric(
            "Complexity Score",
            score
        )

        col3.metric(
            "Selected Pathway",
            selected_pathway
        )

        # Generate response
        with st.spinner(
            "NeuroRoute is processing your request..."
        ):

            answer = process_question(question)

        # Read latest performance log
        log = get_latest_log()

        # Display answer
        st.divider()

        st.subheader("NeuroRoute Answer")

        st.markdown(answer)

        

        if log:

            st.divider()

            st.subheader("Performance Metrics")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Response Time",
                str(log["response_time"]) + " sec"
            )

            col2.metric(
                "Fallback Used",
                "Yes"
                if str(log["fallback_used"]).lower() == "true"
                else "No"
            )

            col3.metric(
                "Verification",
                log["verification_status"]
            )

            st.caption(
                "Actual pathway used: " + log["actual_model"]
            )

    else:

        st.warning("Please enter your question.")




st.divider()

st.subheader("Performance History")

if st.button("View Performance History"):

    log_file = "logs/neuro_route_logs.csv"

    if os.path.exists(log_file):

        with open(log_file, "r", encoding="utf-8") as file:

            rows = list(csv.DictReader(file))

        if rows:

            st.dataframe(
                rows,
                use_container_width=True
            )

        else:

            st.info("No performance records available.")

    else:

        st.info("No performance log found.")



st.divider()

st.title("📊 Performance Analytics")

log_file = "logs/neuro_route_logs.csv"

if os.path.exists(log_file):

    df = pd.read_csv(log_file)

    if not df.empty:

        total_requests = len(df)

        fallback_count = (
            df["fallback_used"]
            .astype(str)
            .str.lower() == "true"
        ).sum()

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Requests",
            total_requests
        )

        col2.metric(
            "Fallback Activations",
            int(fallback_count)
        )

        # Model usage
        st.subheader("Model and Tool Usage")

        st.bar_chart(
            df["actual_model"].value_counts()
        )

        # Complexity distribution
        st.subheader("Complexity Distribution")

        st.bar_chart(
            df["complexity"].value_counts()
        )

        # Average response time
        st.subheader("Average Response Time by Pathway")

        df["response_time"] = pd.to_numeric(
            df["response_time"],
            errors="coerce"
        )

        avg_time = (
            df.groupby("actual_model")["response_time"].mean()
        )

        st.bar_chart(avg_time)

    else:

        st.info("No performance data available.")

else:

    st.info("Performance log not found.")



st.divider()

st.title("🏆 Model Benchmark & Quality Evaluation")

benchmark_file = "benchmark_results.csv"

quality_file = "data/quality_evaluation.csv"



if os.path.exists(benchmark_file):

    benchmark_df = pd.read_csv(benchmark_file)

    st.subheader("1. Model Performance Comparison")

    st.caption(
        "Results from the six-question benchmark run."
    )

    st.dataframe(
        benchmark_df,
        use_container_width=True
    )

    # Average response time
    st.subheader("Average Response Time by Model")

    avg_response = (
        benchmark_df.groupby("Model")["Total Time"].mean()
    )

    st.bar_chart(avg_response)

    # Generation speed
    st.subheader("Average Generation Speed")

    avg_speed = (
        benchmark_df.groupby("Model")["Tokens/Second"].mean()
    )

    st.bar_chart(avg_speed)

    # Complexity-wise response time
    st.subheader("Response Time by Complexity")

    complexity_time = benchmark_df.pivot(
        index="Complexity",
        columns="Model",
        values="Total Time"
    )

    st.bar_chart(complexity_time)

else:

    st.warning("Benchmark results file not found.")


if os.path.exists(quality_file):

    quality_df = pd.read_csv(quality_file)

    st.subheader("2. Answer Quality Evaluation")

    st.dataframe(
        quality_df,
        use_container_width=True
    )

    # Average overall quality
    st.subheader("Average Overall Quality Score")

    avg_quality = (
        quality_df.groupby("Model")["Overall_Score"].mean()
    )

    st.bar_chart(avg_quality)

    # Quality criteria comparison
    st.subheader("Quality Criteria Comparison")

    criteria = [
        "Relevance",
        "Factual_Correctness",
        "Completeness",
        "Clarity"
    ]

    quality_comparison = (
        quality_df.groupby("Model")[criteria].mean()
    )

    st.bar_chart(quality_comparison)

else:

    st.warning("Quality evaluation file not found.")
