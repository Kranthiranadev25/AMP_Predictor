import streamlit as st
from utils import predict_amp

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AMP Predictor",
    page_icon="🧬",
    layout="centered"
)

# ----------------------------
# Title
# ----------------------------
st.title("🧬 Antimicrobial Peptide (AMP) Predictor")

st.markdown("""
This application predicts whether a peptide sequence is an 
**Antimicrobial Peptide (AMP)** or **non-AMP**.

### Model Information
* **Model:** Random Forest
* **Features:** AAC + DPC + Length
* **Selected Features:** Top 50
* **Accuracy:** 91.56%
* **ROC-AUC:** 0.964
""")

st.divider()

# ----------------------------
# Example Sequences
# ----------------------------
with st.expander("Example Sequences"):
    st.write("Likely AMP:")
    st.code("KKRLLKLLKKLL")
    st.write("Likely non-AMP:")
    st.code("MDEQELDQLAEQKLAEELDKLQEE")

# ----------------------------
# Input
# ----------------------------
sequence = st.text_area(
    "Enter Peptide Sequence",
    height=120
)

# ----------------------------
# Predict Button & Logic
# ----------------------------
if st.button("Predict"):
    sequence = sequence.strip().upper()

    # 1. Validation: Empty Check
    if len(sequence) == 0:
        st.error("Please enter a peptide sequence.")
        st.stop()

    # 2. Validation: Amino Acid Character Check
    valid_aas = set("ACDEFGHIKLMNPQRSTVWY")
    invalid = [aa for aa in sequence if aa not in valid_aas]

    if invalid:
        st.error(f"Invalid amino acid(s): {', '.join(sorted(set(invalid)))}")
        st.stop()

    # 3. Model Inference
    result = predict_amp(sequence)
    amp_prob = result["AMP_Probability"]

    # 4. Determine Confidence Level
    if amp_prob >= 90:
        confidence = "Very High"
    elif amp_prob >= 75:
        confidence = "High"
    elif amp_prob >= 60:
        confidence = "Moderate"
    else:
        confidence = "Low"

    # 5. Prediction Status Message
    if result["Prediction"] == "AMP":
        st.success(f"Predicted AMP ({amp_prob}%)")
    else:
        st.warning(f"Predicted non-AMP ({result['non_AMP_Probability']}%)")

    # 6. Dashboard Metrics Display
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("AMP Probability", f"{amp_prob}%")
    with col2:
        st.metric("Sequence Length", len(sequence))
    with col3:
        st.metric("Confidence", confidence)

    st.divider()

    # 7. Detailed Results
    st.subheader("Submitted Sequence")
    st.code(sequence)

    st.subheader("Prediction Details")
    st.write(f"Prediction: **{result['Prediction']}**")
    st.write(f"AMP Probability: **{result['AMP_Probability']}%**")
    st.write(f"non-AMP Probability: **{result['non_AMP_Probability']}%**")
