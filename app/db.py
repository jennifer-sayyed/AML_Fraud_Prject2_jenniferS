import chromadb

client = chromadb.Client()

collection = client.get_or_create_collection("transactions")

def store_transactions(texts):
    for i, text in enumerate(texts):
        collection.add(documents=[text], ids=[str(i)])
