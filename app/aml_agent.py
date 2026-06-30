from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()
llm = ChatOpenAI(model="gpt-4o-mini")

prompt = ChatPromptTemplate.from_template("""
You are an AML compliance assistant.

Analyze:
{transactions}

Detect:
- Structuring
- Large suspicious transfers
- High-risk countries

Return findings clearly.
""")

def analyze_transactions(transactions):
    chain = prompt | llm
    return chain.invoke({"transactions": transactions})