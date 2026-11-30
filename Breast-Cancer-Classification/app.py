import streamlit as st
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

st.set_page_config(page_title="Breast Cancer Classification", page_icon="🧬")
st.title("Breast Cancer Classification")
st.caption("Educational ML demo — Wisconsin Diagnostic dataset")
@st.cache_resource
def train():
    data = load_breast_cancer(as_frame=True)
    X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=.2, random_state=42, stratify=data.target)
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=3000)).fit(X_train, y_train)
    return data, model, X_test, y_test
data, model, X_test, y_test = train()
pred = model.predict(X_test)
a,b,c = st.columns(3)
a.metric("Records", len(data.data)); b.metric("Holdout accuracy", f"{accuracy_score(y_test,pred):.1%}"); c.metric("Features", len(data.feature_names))
st.subheader("Explore a sample")
idx = st.slider("Test sample", 0, len(X_test)-1, 0)
sample = X_test.iloc[[idx]]
result = int(model.predict(sample)[0])
probs = model.predict_proba(sample)[0]
st.success(f"Predicted class: {data.target_names[result].title()}")
st.write(f"Benign probability: {probs[1]:.1%} · Malignant probability: {probs[0]:.1%}")
st.dataframe(sample.T.rename(columns={sample.index[0]:"Value"}))
with st.expander("Model evaluation"):
    st.write("Confusion matrix (actual rows, predicted columns)")
    st.dataframe(pd.DataFrame(confusion_matrix(y_test,pred), index=data.target_names, columns=data.target_names))
    st.text(classification_report(y_test,pred,target_names=data.target_names))
st.warning("For learning only. Never use this app to diagnose or guide healthcare decisions.")
