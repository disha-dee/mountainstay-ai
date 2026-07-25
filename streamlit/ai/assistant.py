import time

from ai.sql_agent import SQLAgent
from ai.insight_generator import InsightGenerator


class Assistant:

    def __init__(self):
        self.sql = SQLAgent()
        self.insight = InsightGenerator()

    def ask(self, question: str):

        start_time = time.time()

        # Generate SQL
        generated_sql = self.sql.generate_sql(question)

        # Execute SQL
        data = self.sql.execute(generated_sql)

        # Generate Insight
        insight = self.insight.generate(
            question,
            data.to_string(index=False)
        )

        execution_time = round(time.time() - start_time, 2)

        return {
            "sql": generated_sql,
            "data": data,
            "insight": insight,
            "execution_time": execution_time
        }