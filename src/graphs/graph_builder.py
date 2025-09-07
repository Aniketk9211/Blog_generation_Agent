from langgraph.graph import StateGraph, START, END

from src.states.blogstate import BlogState
from src.nodes.title_creation import TitleCreationNode
from src.nodes.content_generation import ContentGenerationNode
from src.nodes.language_translation import language_translation
from src.llms.groqllm import GroqLLM

class GraphBuilder:
    def __init__(self,llm):
        self.llm = llm
        self.graph = StateGraph(BlogState)

    def build_graph(self):
        """
        Build a graph to generate a blog post based on a given topic in given language.
        """
        self.title_creation_node = TitleCreationNode(self.llm)
        self.content_generation_node = ContentGenerationNode(self.llm)

        # Nodes
        self.graph.add_node('title_creation',self.title_creation_node.title_creation)
        self.graph.add_node('content_generation',self.content_generation_node.content_generation)

        # Edges
        self.graph.add_edge(START, 'title_creation')
        self.graph.add_edge('title_creation', 'content_generation')
        self.graph.add_edge('content_generation', END)  
        return self.graph
    
    def language_graph(self):
        """
        Build a graph to generate a blog post based on a given topic in given language.
        """
        self.title_creation_node = TitleCreationNode(self.llm)
        self.content_generation_node = ContentGenerationNode(self.llm)
        self.language_translation_node = language_translation(self.llm)
        # Nodes
        self.graph.add_node('title_creation', self.title_creation_node.title_creation)
        self.graph.add_node('content_generation',self.content_generation_node.content_generation)
        self.graph.add_node('hindi_translation', lambda state: self.language_translation_node.translate({**state, 'language': 'hindi'}))
        self.graph.add_node('spanish_translation', lambda state: self.language_translation_node.translate({**state, 'language': 'spanish'}))
        self.graph.add_node('route',self.language_translation_node.route)

        # Edges
        self.graph.add_edge(START, 'title_creation')
        self.graph.add_edge('title_creation', 'content_generation')
        self.graph.add_edge('content_generation', 'route')

        self.graph.add_conditional_edges('route', self.language_translation_node.route_condition,{
            'hindi': 'hindi_translation',
            'spanish': 'spanish_translation',
        })

        self.graph.add_edge('hindi_translation', END)
        self.graph.add_edge('spanish_translation', END)
        return self.graph


    def get_graph(self, usecase: str):
        if usecase == "topic":
            return self.build_graph().compile()
        if usecase == "language":
            return self.language_graph().compile()
        
# below code is for the langSmith langgraph studio

llm = GroqLLM().get_llm()
graph_builder = GraphBuilder(llm)
graph = graph_builder.language_graph().compile()






