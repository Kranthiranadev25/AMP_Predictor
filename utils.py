import pandas as pd
import joblib

rf_model = joblib.load("rf_top50.pkl")

top50_features = joblib.load(
    "top50_features.pkl"
)

def aac(sequence):

    amino_acids = "ACDEFGHIKLMNPQRSTVWY"

    features = {}

    for aa in amino_acids:
        features[aa] = sequence.count(aa)/len(sequence)

    return features

def dpc(sequence):

    amino_acids = "ACDEFGHIKLMNPQRSTVWY"

    dipeptides = [
        aa1 + aa2
        for aa1 in amino_acids
        for aa2 in amino_acids
    ]

    features = {dp: 0 for dp in dipeptides}

    for i in range(len(sequence)-1):

        dp = sequence[i:i+2]

        if dp in features:
            features[dp] += 1

    total_dp = len(sequence)-1

    if total_dp > 0:

        for dp in features:
            features[dp] /= total_dp

    return features

def predict_amp(sequence):

    sequence = sequence.upper()

    aac_features = aac(sequence)

    dpc_features = dpc(sequence)

    features = {}

    features.update(aac_features)

    features.update(dpc_features)

    features["length"] = len(sequence)

    X = pd.DataFrame([features])

    X = X[top50_features]

    probs = rf_model.predict_proba(X)[0]

    return {
        "Prediction":
            "AMP"
            if probs[1] > 0.5
            else "non-AMP",

        "AMP_Probability":
            round(probs[1]*100,2),

        "non_AMP_Probability":
            round(probs[0]*100,2)
    }
