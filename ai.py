import requests


def clean_sql(sql):
    sql = sql.replace("```sql", "")
    sql = sql.replace("```", "")
    return sql.strip()


def is_safe_sql(sql):
    sql_lower = sql.lower().strip()

    forbidden = [
        "drop",
        "delete",
        "update",
        "insert",
        "alter"
    ]

    for word in forbidden:
        if word in sql_lower:
            return False

    return sql_lower.startswith("select")


def generate_sql(question):
    prompt = f"""
You are a SQLite SQL expert.

Database schema:

products(
 id INTEGER,
 name TEXT,
 category TEXT,
 stock INTEGER,
 unit_cost REAL,
 selling_price REAL,
 reorder_level INTEGER,
 supplier TEXT
)

Rules:
- Return SQL only
- Only SELECT queries
- Include relevant columns
- No markdown
- No explanation

Question:
{question}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )

    sql = response.json()["response"]
    sql = clean_sql(sql)

    if not is_safe_sql(sql):
        return None

    return sql

def generate_insight(question, result_df):
    data_text = result_df.to_csv(index=False)

    prompt = f"""
    You are a business analyst.

    Question:
    {question}

    Result data:
    {data_text}

    Give short business insights.
    Use bullet points.
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]