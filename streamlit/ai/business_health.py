from ai.sql_agent import SQLAgent
from ai.insight_generator import InsightGenerator


class BusinessHealth:
    def __init__(self):
        self.sql = SQLAgent()
        self.insight = InsightGenerator()

    def generate_report(self):
        sql = """
        SELECT
            COUNT(*) AS total_bookings,
            ROUND(SUM(room_price), 2) AS total_revenue,
            ROUND(AVG(rating), 2) AS average_rating,
            ROUND(AVG(guests), 2) AS average_guests
        FROM bookings
        """

        df = self.sql.execute(sql)

        question = """
Generate a business health report.

Include the following sections:
1. Executive Summary
2. Strengths
3. Risks
4. Recommendations

Keep the report concise and actionable.
"""

        report = self.insight.generate(
            question,
            df.to_string(index=False)
        )

        return {
            "metrics": df,
            "report": report,
        }