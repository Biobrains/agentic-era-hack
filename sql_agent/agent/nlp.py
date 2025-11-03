import google.generativeai as genai

class NLP:
    def __init__(self, api_key, db):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro-latest')
        self.db = db

    def generate_sql(self, query):
        schema = self.db.get_schema('data')
        prompt = f"""Translate the following natural language query into a SQL query based on the schema below.
Note: The STDDEV function is not available. Please calculate the standard deviation manually.

Schema:
{schema}

Natural Language Query:
{query}

SQL Query:
"""
        response = self.model.generate_content(prompt)
        return response.text
