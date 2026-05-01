from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
from app.config import settings


class LLMService:

    def __init__(self):
        self.llm = ChatGroq(
            model=settings.LLM_MODEL,
            temperature=settings.LLM_TEMPERATURE,
            max_tokens=settings.LLM_MAX_TOKENS,
            api_key=settings.GROQ_API_KEY,
        )

    def extract_interaction_data(self, text: str) -> dict:
        prompt = f"""
Extract structured JSON from this interaction:

{text}

Return ONLY JSON:
- hcp_name
- specialty
- summary
- sentiment (positive/neutral/negative)
- follow_up
- interaction_type
"""

        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            return json.loads(response.content)
        except:
            return {}

    def analyze_sentiment(self, text: str) -> str:
        prompt = f"Return sentiment (positive, neutral, negative): {text}"

        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            sentiment = response.content.strip().lower()
            return sentiment if sentiment in ["positive", "neutral", "negative"] else "neutral"
        except:
            return "neutral"

    def generate_followup_suggestions(self, hcp_name: str, notes: str):
        prompt = f"""
Suggest 3 follow-ups for:

HCP: {hcp_name}
Notes: {notes}
Return JSON list only.
"""

        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            return json.loads(response.content)
        except:
            return []


llm_service = LLMService()