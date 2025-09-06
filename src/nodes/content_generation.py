from src.states.blogstate import BlogState

class ContentGenerationNode:
    """
    A node for generating blog content based on a given title.
    """


    def __init__(self, llm):
        self.llm = llm

    def content_generation(self, state: BlogState):
        """
        Generate the main content of the blog post
        """
        if 'blog' in state and 'title' in state['blog'] and state['blog']['title']:
            title = state['blog']['title']
            # language = state['current_language']
            prompt = """
                    You are a skilled content strategist and copywriter. I will provide you with a blog title, 
                    and your task is to generate a detailed blog post based on that title. The blog post should:
                    Be well-structured with an introduction, body, and conclusion.
                    Use clear and concise language.
                    Be engaging and informative.
                    Include relevant keywords naturally for SEO.
                    Maintain a consistent tone and style throughout the post.
                    and the output be in markdown format.
                    Title: {title}
                    Output format:
                    Blog content here
                    """
            system_message = prompt.format(title=title)
            blog_content = self.llm.invoke(system_message)
            return {"blog": {"title": state['blog']['title'],"content": blog_content.content}}
        return {"blog": {"title": state['blog']['title'], "content": "No title provided"}}
