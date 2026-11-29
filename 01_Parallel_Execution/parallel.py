from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_KEY")

load_dotenv()

llm = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0
)
parser = StrOutputParser()
technical_prompt = ChatPromptTemplate.from_template(
    "Explain {topic} from a technical perspective in less than 50 words."
)

simple_prompt = ChatPromptTemplate.from_template(
    "Explain {topic} like you are teaching a beginner in less than 50 words."
)

interview_prompt = ChatPromptTemplate.from_template(
    "Explain {topic} from an interview perspective in less than 50 words."
)

technical_chain = technical_prompt | llm | parser
simple_chain = simple_prompt | llm | parser
interview_chain = interview_prompt | llm | parser

parallel_chain = RunnableParallel(
    technical=technical_chain,
    beginner=simple_chain,
    interview=interview_chain
)

result = parallel_chain.invoke({
    "topic": "Self Attention"
})

print("TECHNICAL:")
print(result["technical"])

print("\nBEGINNER:")
print(result["beginner"])

print("\nINTERVIEW:")
print(result["interview"])