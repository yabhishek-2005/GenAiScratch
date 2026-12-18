# GenAI Lec-1 — LangChain Fundamentals

A hands-on learning repository covering the core building blocks of **LangChain** with multiple LLM providers, prompt templates, multi-turn chat history, and text embeddings.

## Project Structure

```text
GenAi-Lec-1/
├── CHAT_MODELS/
│   ├── chat.py          # Interactive multi-turn CLI chatbot with message history
│   ├── template.py      # Dynamic prompt templates using ChatPromptTemplate
│   └── huggingface.py   # Using Hugging Face models via ChatHuggingFace & HuggingFaceEndpoint
├── EmbeddingModels/
│   └── embed.py         # Generating text embeddings with NVIDIAEmbeddings
├── .gitignore           # Excludes .env and .venv/ from version control
└── requirements.txt     # Project dependencies
```

## Key Learnings

### 1. Environment & API Key Management
- Used `python-dotenv` (`load_dotenv()`) to load provider API keys (`GROQ_API_KEY`, `NVIDIA_API_KEY`, `MISTRAL_API_KEY`, `HUGGINGFACEHUB_API_TOKEN`) from `.env`.
- Configured `.gitignore` to exclude `.env` and `.venv/` so secrets and virtual environments are never pushed to GitHub.

### 2. Chat Models (`CHAT_MODELS/chat.py`)
- Initialized and compared different LangChain chat model integrations:
  - `ChatGroq` (`langchain-groq`)
  - `ChatNVIDIA` (`langchain-nvidia-ai-endpoints`)
  - `ChatMistralAI` (`langchain-mistralai`)
- Built a stateful terminal chat loop using `langchain_core.messages`:
  - `SystemMessage` to set the assistant's persona
  - `HumanMessage` to store user inputs
  - `AIMessage` to store model replies and preserve conversation context across turns
- Learned how `max_tokens` affects reasoning models (such as `openai/gpt-oss-120b`), where reasoning tokens share the `max_tokens` budget with the final output.
- Learned to check exit conditions (e.g. `prompt == "0"`) *before* appending messages to conversation history.

### 3. Prompt Templates (`CHAT_MODELS/template.py`)
- Used `ChatPromptTemplate.from_messages([...])` to build reusable, parameterized system + human prompts with `{topic}` placeholders.
- Passed variables cleanly using `prompt_template.invoke({"topic": quest})` before invoking the chat model.

### 4. Hugging Face Integration (`CHAT_MODELS/huggingface.py`)
- Learned the difference between:
  - `HuggingFaceEndpoint` (calls Hugging Face's hosted Inference Providers API; requires supported provider + credits)
  - `HuggingFacePipeline` (runs models locally using `transformers` + `torch`)
- Wrapped the endpoint LLM with `ChatHuggingFace(llm=llm)` so `.invoke()` returns an `AIMessage` with `.content` instead of a raw `str`.

### 5. Text Embeddings (`EmbeddingModels/embed.py`)
- Explored generating vector representations of text using `NVIDIAEmbeddings` (`embed_query` for a single string vs. `embed_documents` for a list of strings) and `HuggingFaceEmbeddings`.
- Learned the importance of matching exact provider model IDs (e.g., `mistral-small-latest` for Mistral, valid `nvidia/...` IDs for NVIDIA, and provider-supported repo IDs for Hugging Face).

## Setup & Usage

1. **Create and activate a virtual environment, then install dependencies:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. **Add your API keys in a `.env` file** at the project root:
   ```env
   GROQ_API_KEY=your_groq_key
   NVIDIA_API_KEY=your_nvidia_key
   MISTRAL_API_KEY=your_mistral_key
   HUGGINGFACEHUB_API_TOKEN=your_hf_token
   ```

3. **Run any script:**
   ```powershell
   python CHAT_MODELS\chat.py
   python CHAT_MODELS\template.py
   python CHAT_MODELS\huggingface.py
   python EmbeddingModels\embed.py
   ```
