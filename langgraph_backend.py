from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

class ChatState(TypedDict):
    messages : Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState):
    messages = state["messages"]
    response = llm.invoke(messages)
    return {'messages': [response]}


checkpointer = MemorySaver()
graph = StateGraph(ChatState)
graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)
chatbot = graph.compile(checkpointer=checkpointer)
# thread_id = '1'

# while True:
#     user_message = input("Type your message: ")
#     print(f"UserMessage : {user_message}")
#     if user_message.strip().lower() in ['exit', 'quit', 'bye']:
#         break
    
#     config = {'configurable' : {'thread_id' : thread_id}}
#     response = workflow.invoke({'messages' : [HumanMessage(content=user_message)]}, config=config)
#     print(f"AIMessage: {response['messages'][-1].content[-1]["text"]}")

