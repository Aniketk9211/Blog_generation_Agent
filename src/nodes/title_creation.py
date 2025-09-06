from src.states.blogstate import BlogState


class TitleCreationNode:
    """
    A node for creating titles based on a given topic and language.
    """

    def __init__(self, llm):
        self.llm = llm

    def title_creation(self, state: BlogState):
        '''
        Create the title of the blog post
        '''
        if 'topic' in state and state['topic']:
            topic = state['topic']
            # language = state['current_language']
            prompt = """
                    You are a skilled content strategist and copywriter. I will provide you with a topic, 
                    and your task is to generate catchy, SEO-friendly blog post single title. The titles should:
                    Be concise (under 12 words).
                    Be engaging and spark curiosity.
                    Be clear about the subject matter.
                    Avoid clickbait but remain attractive to readers.
                    Include relevant keywords naturally.
                    and the output be in markdown format.
                    Topic: {topic}
                    Output format:
                    Title
                    """
            system_message = prompt.format(topic=topic)
            title = self.llm.invoke(system_message)
            return {"blog": {"title": title.content}}
        return {"blog": {"title": "No topic provided"}}