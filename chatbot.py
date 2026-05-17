import chromadb
import ollama  # Ensure Ollama is installed and importable

# Connect to the same persistent database
client = chromadb.PersistentClient(path="chroma/mydb")

# Get the FAQ collection
collection = client.get_or_create_collection(name="faq_collection")
prompt = 'Answer the user’s question clearly and concisely, using the retrieved FAQ as reference.'

while True:
    question = input("Enter your question: ")
    if(question == "stop"):
        break

    results = collection.query(
        query_texts=[question],
        n_results=1  # get the most relevant FAQ
    )
    full_prompt = prompt + " " + results["documents"][0][0]

    response = ollama.chat(
            model="gemma3:4b",
            messages=[{"role": "user", "content": full_prompt}]
        )
    ai_output = response["message"]["content"]
    print(ai_output)
