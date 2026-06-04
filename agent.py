from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent
from langchain_ollama import ChatOllama
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from custom_tools import calculate_max_revenue
from prompt import SQL_AGENT_PREFIX

#=============
#DATABASE
#=============
db = SQLDatabase.from_uri("sqlite:///grocery_data.db")


#===========
#llm model
#===========
llm = ChatOllama(
    model="mistral",
    temperature=0,
)


#=======================
#STOP Tokens (for ReAct)
#prventing hallucinatin or creating fake data
#=======================

llm_with_stop = llm.bind(stop=["Observation:", "Observation", "Final Answer:", "\n\t"])



#==================
#SQL tool kit
#===================
toolkit = SQLDatabaseToolkit(db=db, llm=llm)
sql_tools = toolkit.get_tools()


#================
#adding custom tools
#================
tools = sql_tools + [calculate_max_revenue]


#===============
#creating agent
#================

agent = create_sql_agent(
    llm= llm_with_stop,
    toolkit = toolkit,
    extra_tools = [calculate_max_revenue],
    agent_type="zero-shot-react-description", #no training needed use ReAct 
    verbose = True, #show thoughts and all the actions
    max_iterations=7,
    handle_parsing_errors = True,
    prefix = SQL_AGENT_PREFIX
)


# ======================
# ASK FUNCTION
# ======================
def ask_agent(question):
    response = agent.invoke({"input": question})
    return response["output"]

