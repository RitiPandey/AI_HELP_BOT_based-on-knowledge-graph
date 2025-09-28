import json, os, openai
from .knowledge_graph import KG
from .api_integrations import get_weather
from .nlp_processor import preprocess

class ChatBot:
    def __init__(self):
        with open("data/static_data.json", 'r', encoding='utf-8') as f:
            self.static = json.load(f)
        self.kg = KG()
        openai.api_key = os.getenv("OPENAI_API_KEY")

    def answer(self, q: str) -> str:
        ql = q.lower()
        if "weather" in ql: return get_weather()
        if "hod" in ql:     return self.static["college_info"]["hod_cs"]
        if "course" in ql:  return ", ".join(self.static["college_info"]["courses"])
        if "event"  in ql:  return "; ".join([f"{e['name']} on {e['date']}" for e in self.static["college_info"]["events"]])
        # fallback to GPT
        if openai.api_key:
            res = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role":"user","content":q}],
                max_tokens=120
            )
            return res.choices[0].message.content.strip()
        return "Sorry, I don't know that yet."
