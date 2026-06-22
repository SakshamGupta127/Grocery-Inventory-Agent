from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_ollama import ChatOllama
from langchain.agents import create_react_agent, AgentExecutor
from langchain_core.prompts import PromptTemplate
from custom_tools import calculate_max_revenue
from prompt import SQL_AGENT_PREFIX

# =============
# DATABASE
# =============
db = SQLDatabase.from_uri("sqlite:///grocery_data.db")

# ===========
# LLM MODEL
# ===========
llm = ChatOllama(
    model="mistral",
    temperature=0,
)

# =======================
# STOP TOKENS (for ReAct)
# preventing hallucination or creating fake data
# =======================
llm_with_stop = llm.bind(stop=["Observation:", "Observation", "Final Answer:", "\n\t"])

# ==================
# SQL TOOLKIT
# ===================
toolkit = SQLDatabaseToolkit(db=db, llm=llm)
sql_tools = toolkit.get_tools()

# ================
# ADDING CUSTOM TOOLS (sare tools ek list mein)
# ================
tools = sql_tools + [calculate_max_revenue]

# ===========================================
# Step 1+2: Build the ReAct prompt manually
# SQL_AGENT_PREFIX (prompt.py) mein already apna
# reasoning format + rules + examples likhe hain.
# Yahan sirf ReAct ke 4 ZAROORI placeholders
# ({tools}, {tool_names}, {input}, {agent_scratchpad})
# jod rahe hain — kuch extra instructions nahi.
# ===========================================
template = SQL_AGENT_PREFIX + """
Available tools: {tools}
Tool names: {tool_names}

Question: {input}
{agent_scratchpad}"""

prompt = PromptTemplate.from_template(template)

# ======================================================
# Step 3: Create the ReAct agent manually with the pulled prompt
# ======================================================
agent = create_react_agent(
    llm=llm_with_stop,
    tools=tools,
    prompt=prompt,
)

# ======================
# Step 4: Wrap it with AgentExecutor
# ======================
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=7,
    handle_parsing_errors=True,
)

# ======================
# ASK FUNCTION
# ======================
def ask_agent(question):
    response = agent_executor.invoke({"input": question})
    return response["output"]
