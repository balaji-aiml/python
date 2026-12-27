# pip install transformers
# bert-question-answering
from transformers import pipeline

nlp = pipeline("question-answering",
               model = "deepset/bert-base-cased-squad2")
with open("info.txt", "r") as f:
    context = f.read()
question = input("Enter your question: ")
result = nlp(question=question, context=context)
print(f"Answer: {result['answer']}")
