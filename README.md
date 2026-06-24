AI SQL Analyst Bot

An AI-powered inventory analytics bot that converts natural language questions into SQL queries and executes them on a SQLite database.

Features
Ask inventory questions in natural language
Local LLM-powered SQL generation using Ollama + Phi3
Automatic SQL execution on SQLite
Interactive UI with Streamlit
SQL safety validation for SELECT-only queries
Example Questions
top 5 products by stock
inventory value
low stock items
show supplier summary
Tech Stack
Python
Streamlit
SQLite
Pandas
Ollama
Phi3
Project Architecture

User Question
→ LLM (Phi3)
→ Generate SQL
→ SQL Validation
→ SQLite Query
→ Result Table

Installation
git clone <repo-url>
cd PythonProject12
pip install -r requirements.txt
streamlit run app.py
Future Improvements
AI-generated business insights
Automatic charts
Multi-step SQL agent reasoning