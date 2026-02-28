import streamlit as st
import pandas as pd
import plotly.express as px
import json
from openai import OpenAI

from data_utils import load_data, dataset_overview
from prompts import SYSTEM_PROMPT, EXAMPLES

st.set_page_config(page_title="OLAP Assistant", layout="wide")
st.title("AI-Powered OLAP Assistant (Tier 2)")

df = load_data()

st.sidebar.header("Dataset Overview")
overview = dataset_overview(df)
for k, v in overview.items():
    st.sidebar.write(f"**{k}:** {v}")

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

query = st.text_input("Ask a business question:")

if query:
    with st.spinner("Processing..."):
        prompt = SYSTEM_PROMPT + EXAMPLES + "\nUser: " + query
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        try:
            instruction = json.loads(response.choices[0].message.content)

            result = None

            if instruction["operation"] == "group":
                result = df.groupby(instruction["group_by"])[instruction["metric"]].agg(instruction["aggregation"]).reset_index()

            elif instruction["operation"] == "slice":
                result = df[df[instruction["dimension"]] == instruction["value"]]

            elif instruction["operation"] == "dice":
                result = df.copy()
                for d, v in instruction["filters"].items():
                    result = result[result[d] == v]

            elif instruction["operation"] == "drill-down":
                result = df.groupby(instruction["level"])[instruction["metric"]].sum().reset_index()

            elif instruction["operation"] == "compare":
                result = df.groupby(instruction["dimension"])[instruction["metric"]].sum().reset_index()

            st.success(f"OLAP Operation: {instruction['operation']}")
            st.dataframe(result)

            if result is not None and len(result.columns) >= 2:
                fig = px.bar(result, x=result.columns[0], y=result.columns[1])
                st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error("Failed to process the query.")
            st.code(str(e))