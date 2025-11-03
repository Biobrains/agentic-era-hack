from sql_agent.database.database import Database
from sql_agent.agent.nlp import NLP

class Agent:
    def __init__(self, api_key, db_name="sql_agent.db"):
        self.db = Database(db_name=db_name)
        self.nlp = NLP(api_key=api_key, db=self.db)

    def _clean_sql(self, sql_query):
        # Remove markdown formatting
        if "```sql" in sql_query:
            sql_query = sql_query.split("```sql")[1]
            sql_query = sql_query.split("```")[0]
        return sql_query.strip()

    def execute(self, query):
        sql_query = self.nlp.generate_sql(query)
        cleaned_sql = self._clean_sql(sql_query)
        return self.db.execute_query(cleaned_sql)
