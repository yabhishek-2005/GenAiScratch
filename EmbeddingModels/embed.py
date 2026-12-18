from dotenv import load_dotenv
load_dotenv()

from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

embedder = NVIDIAEmbeddings(model="nemotron-3.5-embed-8b")
text = ["Hi this is abhishek"]
vector = embedder.embed_query(text)
print(vector)