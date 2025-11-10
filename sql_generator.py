import openai  # ✅ THIS MUST BE FIRST
from config import OPENAI_API_KEY, OPENAI_MODEL

# ✅ Set your API key
openai.api_key = OPENAI_API_KEY

def generate_sql(user_question, table_metadata):
    prompt = f"""
    You are a data analyst. Based on the following table structure:\n{table_metadata}\n
    Convert the user question into a valid Snowflake SQL query.
    User question: "{user_question}"
    SQL:
    """
    response = openai.chat.completions.create(  # ✅ Correct usage for SDK ≥1.0
        model=OPENAI_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content.strip()
