import chromadb

client = chromadb.PersistentClient(
    path="./db"
)

collection = client.get_or_create_collection("docs")

with open("k8s.txt", "r") as file:
    content = file.read()

collection.add(
    documents=[content],
    ids=["k8s"])

print("Embedding added to collection 'docs' with ID 'k8s'")