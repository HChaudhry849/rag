import chromadb 
#Chroma db has built in all-MiniLM-L6-v2
client = chromadb.PersistentClient(path="chroma/mydb")

collection = client.get_or_create_collection(
    name="faq_collection"
)

my_list = []
my_ids=[]
count = 0

with open('data/faq.txt') as topo_file:
    for line in topo_file:
        count = count+1
        my_list.append(line)
        my_ids.append(f"faq{count}")
        print(count)
        print (line)

collection.add(
    documents=my_list,
    ids=my_ids
)

print("FAQs saved to database!")

