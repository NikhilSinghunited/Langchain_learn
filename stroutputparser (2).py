from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()
llm = GoogleGenerativeAI(model="gemini-2.5-flash")
#1st prompt->detailed report
template1=PromptTemplate(
    template='write a detailed report on {topic}',
    input_variables=['topic']

)
#2nd prompt->summary
template2=PromptTemplate(
    template='write a 5 line summary on the following text. /n {text}'
)
parser=StrOutputParser()

chain = template1 | llm | parser | template2 | llm |parser //sequential chaining
res = chain.invoke({'topic':'hockey'})
print(res)