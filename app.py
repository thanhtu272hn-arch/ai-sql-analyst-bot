import streamlit as st
from ai import generate_sql
from database import run_query
from ai import generate_insight

st.title("AI SQL Analyst Bot")
question = st.text_input("Ask a question about inventory")

if st.button("Ask AI"):
    sql = generate_sql(question)

    if sql:
        st.subheader("Generated SQL")
        st.code(sql, language="sql")

        result_df = run_query(sql)

        st.subheader("Result")
        st.dataframe(result_df)

        insight = generate_insight(question, result_df)
        st.subheader("AI Insight")
        st.write(insight)

    else:
        st.error("I don't understand that question yet.")

df = run_query("SELECT * FROM products")


