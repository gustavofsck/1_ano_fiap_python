#saidas estruturadas
from pydantic import BaseModel
from openai import OpenAI
from google.colab import userdata
import os
from datetime import date

os.environ["OPENAI_API_KEY"] = userdata.get('OPENAI_API_KEY')

hoje = str(date.today())

client = OpenAI()

class CalendarEvent(BaseModel):
    name: str
    date: str
    participants: list[str]

completion = client.beta.chat.completions.parse(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": f"Extract the event information. Extract date in format dd/mm/Y. Consider today as {hoje}" },
        {"role": "user", "content": "Alice e Bob vão ma feira de ciencias na sexta-feira"},
    ],
    response_format=CalendarEvent,
)

event = completion.choices[0].message.parsed
event
