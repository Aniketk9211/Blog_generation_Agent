from fastapi import FastAPI, Request, HTTPException
from dotenv import load_dotenv
import os
import uvicorn

from src.llms.groqllm import GroqLLM
from src.graphs.graph_builder import GraphBuilder

load_dotenv(dotenv_path="src/.env")
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")


app = FastAPI()
@app.post("/generateblog")
async def generate_blog(request: Request):
    try:
        data = await request.json()
        topic = data.get("topic","")
        language = data.get("language","")
        state = {
            "topic": topic,
            "language": language.lower()
        }

        # initialize LLM
        llm = GroqLLM().get_llm()

        # initialize graph
        graph_builder = GraphBuilder(llm)
        if topic and not language: 
            graph = graph_builder.get_graph(usecase="topic")
            result = graph.invoke(state)
        elif language:
            graph = graph_builder.get_graph(usecase="language")
            result = graph.invoke(state)

        return {"result": result}
    except Exception as e:
        print(f"error {e}")
        raise HTTPException(status_code=500, detail=str(e))
        return {"error": str(e)}
    

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)