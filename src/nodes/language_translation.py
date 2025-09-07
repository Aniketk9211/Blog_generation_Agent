from langchain_core.messages import HumanMessage
from src.states.blogstate import BlogState,Blog

class language_translation():
    def __init__(self,llm):
        self.llm = llm

    def translate(self, state: BlogState):
        """
        Translate the blog content to given language
        """
        if 'blog' in state and 'content' in state['blog'] and state['blog']['content']:
            content = state['blog']['content']
            language = state['language']
            prompt = f"""
                    You are a skilled translator. I will provide you with a blog content, 
                    and your task is to translate the content to {language}. The translated content should:
                    Maintain the original meaning and tone.
                    Be culturally appropriate for {language} speaking audiences.
                    Adapt idioms and expressions to fit the cultural context for {language}.
                    Use clear and concise language.
                    Ensure proper grammar and syntax.
                    and the output be in markdown format.
                    Original Content: {content}
                    Output format:
                    Translated blog content here
                    """
            messages = [HumanMessage(content=prompt.format(content=content, language=language))]
            translated_content = self.llm.invoke(messages)

            return {"blog": {"title": state['blog']['title'], "content": translated_content}}
        return {"blog": {"content": "No content provided"}}

    def route(self,state:BlogState):
        """
        Route to the appropriate translation node based on the selected language.
        """
        return {"language": state["language"]}
    
    def route_condition(self,state:BlogState):
        if state["language"] == "hindi":
            return "hindi"
        elif state["language"] == "spanish":
            return "spanish"   
        else: 
            return state["language"]