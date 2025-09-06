# from langchain.schema import Runnable, RunnableConfig
# from typing import Any, Dict, List, Optional, Callable
from langchain.graphs import StateGraph, START, END

from src.states.blogstate import BlogState
from src.nodes.title_creation import TitleCreationNode
from src.nodes.content_generation import ContentGenerationNode

class GraphBuilder:
    def __init__(self,llm):
        self.llm = llm
        self.graph = StateGraph(BlogState)

    def build_graph(self):
        """
        Build a graph to generate a blog post based on a given topic and language.
        """
        self.title_creation_node = TitleCreationNode(llm)
        self.content_generation_node = ContentGenerationNode(llm)
        # Nodes 
        self.graph.add_node('title_creation',self.title_creation_node.title_creation)
        self.graph.add_node('content_generation',self.content_generation_node.content_generation)

        # Edges
        self.graph.add_edge(START, 'title_creation')
        self.graph.add_edge('title_creation', 'content_generation')
        self.graph.add_edge('content_generation', END)  

        return self.graph    





