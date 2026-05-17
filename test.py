import chromadb

# Connect to the same persistent database
client = chromadb.PersistentClient(path="chroma/mydb")

# Get the FAQ collection
collection = client.get_or_create_collection(name="faq_collection")

# Example user questions to test
test_questions = [
    "How do I request a workstation checkup?",
    "When can I work remotely?",
    "What is the wellness stipend?",
    "How much is the referral bonus for engineering hires?",
]

# Query each test question
for question in test_questions:
    results = collection.query(
        query_texts=[question],
        n_results=1  # get the most relevant FAQ
    )
    print(f"\nQuestion: {question}")
    print("Top matching FAQ:")
    print(results["documents"][0][0])
    print("-" * 60)