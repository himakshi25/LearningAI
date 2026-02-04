# EXECUTE THESE COMMANDS TO RUN THIS SCRIPT
# pyenv install 3.11.9
# pyenv global 3.11.9
# python --version
# python -m venv vertex-env
# source vertex-env/bin/activate
# pip install --upgrade pip
# pip install google-cloud-aiplatform vertexai google-auth
# # Authenticate using service account creds
# export GOOGLE_APPLICATION_CREDENTIALS="$HOME/keys/vertex-sa.json"
# gcloud services enable \
#   aiplatform.googleapis.com \
#   cloudresourcemanager.googleapis.com \
#   iam.googleapis.com
# gcloud config set project <PROJECT_ID>
# python ragWithVertexAi.py



from vertexai.preview import rag
from vertexai.preview.generative_models import GenerativeModel, Tool
import vertexai

projectid = "grand-jigsaw-486306-j7"
display_name = "My First Project"
paths = ["https://drive.google.com/file/d/1EHeSLZWBsc4rXPfGwdOynGEOmFf4fVIj/"]

vertexai.init(project=projectid, location="europe-west1")

rag_model = GenerativeModel(model_name="gemini-2.5-pro")
print("Basic rag_model created")
response = rag_model.generate_content("summarise the resume kunal")
print(response.text)

# # Test script to check whether this project can access the model or not.
# for model_name in ["gemini-2.5-pro", "gemini-2.5-flash-lite", "gemini-2.0-flash-001"]:
#     try:
#         model = GenerativeModel(model_name)
#         out = model.generate_content("ping")
#         print(f"✅ Access OK: {model_name}")
#     except Exception as e:
#         print(f"❌ No access: {model_name} -> {e}")

# # Create corpus only if not avaialble, otherwise use rag_corpus.name
# def get_or_create_corpus(display_name: str):
#     corpora = rag.list_corpora()

#     for corpus in corpora:
#         if corpus.display_name == display_name:
#             print("✅ Reusing existing RAG corpus:", corpus.name)
#             return corpus

#     print("🆕 Creating new RAG corpus...")
#     return rag.create_corpus(display_name=display_name)


# rag_corpus = get_or_create_corpus(display_name)

RAG_CORPUS_NAME = "projects/1025823718368/locations/europe-west1/ragCorpora/4611686018427387904"

print(RAG_CORPUS_NAME)

response = rag.import_files(RAG_CORPUS_NAME, paths)

print("file imported to rag_corpus")
print(response)

response = rag.retrieval_query(rag_corpora = [RAG_CORPUS_NAME], text="summarise the resume of kunal")

print("Direct Context retrieval")
print(response)

rag_retrieval_tool = Tool.from_retrieval(
    retrieval=rag.Retrieval(
        source=rag.VertexRagStore(rag_corpora=[RAG_CORPUS_NAME])
    )
    )

print("rag_retrieval_tool created")
print(rag_retrieval_tool)

rag_model = GenerativeModel(model_name="gemini-2.5-pro", tools=[rag_retrieval_tool])

print("rag_model created with retrieval tool")
print(rag_model)

response = rag_model.generate_content("summarise the resume of kunal")
print(response.text)