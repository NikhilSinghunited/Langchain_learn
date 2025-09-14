from langchain_google_genai import GoogleGenerativeAI
from langchain_core.tools import tool
import requests

from langchain_community.tools import DuckDuckGoSearchRun

from dotenv import load_dotenv

from langchain.agents import create_react_agent,AgentExecutor
from langchain import hub
load_dotenv()
# search_tool=DuckDuckGoSearchRun(backend="news",output_format="list",region="gurgaon",max_results=1)
search_tool = DuckDuckGoSearchRun()
results=search_tool.invoke('top news in india today')
#print(results)
llm=GoogleGenerativeAI(model='gemini-2.5-flash')
output=llm.invoke('hi')
#print(output)
prompt=hub.pull("hwchase17/react")
#crate REACT agent manually with pulled prompt
agent=create_react_agent(
    llm=llm,
    tools=[search_tool],
    prompt=prompt
)
#wrap it up with agent executor
agent_executor=AgentExecutor(
    agent=agent,
    tools=[search_tool],
    verbose=True#ye dikhayega kaise agent execute ho raha hai
)
#invoke
final=agent_executor.invoke({"input": "3 ways to reach goa from delhi"})
print(final)
