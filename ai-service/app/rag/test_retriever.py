from app.rag.retrieve import retrieve

question = "When will Banana Juice be available?"

context = retrieve(question)

print(context)
