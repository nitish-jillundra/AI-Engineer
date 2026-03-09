import os
os.environ["USER_AGENT"] = "RAGAgent/1.0"
import bs4
from langchain.agents import AgentState, create_agent
from langgraph.graph import MessagesState
from langchain_community.document_loaders import WebBaseLoader
from langchain.messages import MessageLikeRepresentation
from langchain_text_splitters import RecursiveCharacterTextSplitter