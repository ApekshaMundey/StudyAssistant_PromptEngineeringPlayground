import streamlit as st
import time
import json

from prompts import *
from llm import generate_response

# -----------------------------
# Page Title
# -----------------------------
st.title("📚 Study Assistant")

# -----------------------------
# Inputs
# -----------------------------
topic = st.text_input(
    "Enter Topic",
    placeholder="Recursion"
)

level = st.selectbox(
    "Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

mode = st.radio(
    "Mode",
    [
        "Single Technique",
        "Compare All Techniques"
    ]
)

# -----------------------------
# Single Technique Mode
# -----------------------------
if mode == "Single Technique":

    technique = st.selectbox(
        "Prompt Technique",
        [
            "Zero Shot",
            "Role Prompting",
            "Few Shot",
            "Chain of Thought",
            "Structured Output"
        ]
    )

    if st.button("Generate", use_container_width=True):

        if not topic:
            st.warning("Please enter a topic.")
            st.stop()

        # Prompt Selection
        if technique == "Zero Shot":
            prompt = zero_shot_prompt(topic)

        elif technique == "Role Prompting":
            prompt = role_prompt(topic, level)

        elif technique == "Few Shot":
            prompt = few_shot_prompt(topic)

        elif technique == "Chain of Thought":
            prompt = cot_prompt(topic)

        elif technique == "Structured Output":
            prompt = structured_prompt(topic)

        # Status + Timer
        start = time.time()

        with st.spinner("Generating response..."):
            response = generate_response(prompt)

        end = time.time()

        st.success("✅ Response Generated")

        # Prompt Display
        st.subheader("Generated Prompt")
        st.code(prompt)

        st.caption(
            f"⏱ Response generated in {end-start:.2f} seconds"
        )

        # Response Display
        st.subheader("LLM Response")

        if technique == "Structured Output":

            try:
                st.json(json.loads(response))
            except:
                st.markdown(response)

        else:
            st.markdown(response)

# -----------------------------
# Compare Mode
# -----------------------------
else:

    if st.button("Compare All Techniques", use_container_width=True):

        if not topic:
            st.warning("Please enter a topic.")
            st.stop()

        prompts = {
            "Zero Shot":
                zero_shot_prompt(topic),

            "Role Prompting":
                role_prompt(topic, level),

            "Few Shot":
                few_shot_prompt(topic),

            "Chain of Thought":
                cot_prompt(topic),

            "Structured Output":
                structured_prompt(topic)
        }

        total_start = time.time()

        for technique_name, prompt in prompts.items():

            with st.spinner(
                f"Generating using {technique_name}..."
            ):
                response = generate_response(prompt)

            st.subheader(f"📝 {technique_name}")

            with st.expander("View Prompt"):
                st.code(prompt)

            if technique_name == "Structured Output":

                try:
                    st.json(json.loads(response))
                except:
                    st.markdown(response)

            else:
                st.markdown(response)

            st.divider()

        total_end = time.time()

        st.success("✅ Comparison Complete")

        st.caption(
            f"⏱ Total time: {total_end-total_start:.2f} seconds"
        )