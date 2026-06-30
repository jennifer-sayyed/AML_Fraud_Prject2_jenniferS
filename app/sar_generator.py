from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

prompt = PromptTemplate.from_template("""
Analyze these transactions:
{data}

Generate a Suspicious Activity Report (SAR):
Include summary, risk level, flagged transactions.
""")

def generate_sar(data):
    chain = prompt | llm
    return chain.invoke({"data": data})