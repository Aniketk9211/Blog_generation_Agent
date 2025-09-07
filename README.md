## Blog Generation Agent

This project is an AI-powered blog generator and translator built with FastAPI, LangChain, and LangGraph. It generates blog content on a given topic and can translate the blog into multiple languages (e.g., Hindi, Spanish) using LLMs.

### Features
- Generate blog posts on any topic using LLMs
- Translate generated blogs to Hindi or Spanish
- Modular graph-based workflow using LangGraph
- REST API for integration

### Project Structure

- `app.py` - FastAPI server exposing the `/generateblog` endpoint
- `src/llms/groqllm.py` - LLM wrapper for Groq API
- `src/graphs/graph_builder.py` - Defines the LangGraph workflow
- `src/nodes/` - Contains nodes for content generation, translation, and title creation
- `src/states/blogstate.py` - Blog state and schema definitions
- `src/.env` - Environment variables (API keys, etc.)
- `langgraph.json` - LangGraph Studio configuration

### Setup Instructions

1. **Clone the repository**
2. **Create and activate a Python virtual environment**
	```cmd
	python -m venv .venv
	.\.venv\Scripts\activate
	```
3. **Install dependencies**
	```cmd
	pip install --upgrade pip
	pip install -r requirements.txt
	pip install langchain-groq
	pip install langgraph-cli[inmem]
	```
4. **Configure environment variables**
	- Edit `src/.env` and add your API keys:
	  ```
	  GROQ_API_KEY=your_groq_api_key
	  LANGSMITH_API_KEY=your_langsmith_api_key
	  LANGSMITH_PROJECT=Blog_Generation
	  ```

### How to Run

1. **Start the FastAPI server**
	```cmd
	uvicorn app:app --reload
	```
	The API will be available at `http://localhost:8000/generateblog`.

2. **Test the API**
	- Use Postman or `curl` to send a POST request:
	  ```json
	  {
		 "topic": "AI Agents",
		 "language": "hindi"
	  }
	  ```

3. **(Optional) Use LangGraph Studio**
	- Start LangGraph Studio:
	  ```cmd
	  langgraph dev
	  ```
	- Open the Studio in your browser and interact with the graph defined in `langgraph.json`.

### Troubleshooting
- Ensure all required Python packages are installed.
- Make sure your `.env` file is in `src/.env` and contains valid API keys.
- If you get module import errors, check your virtual environment and package versions.
- For LangGraph Studio errors, verify the `langgraph.json` configuration and that the API server is running.

### License
MIT
