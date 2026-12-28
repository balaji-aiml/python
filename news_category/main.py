from transformers import pipeline

model = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

with open("categories.json", "r") as f:
    categories = json.load(f)

a = input("Enter the text to classify: ")
result = model(a, categories)
print(f"Input text: {a}")
print(f"Predicted category: {result['labels'][0]} with score {result['scores'][0]}")