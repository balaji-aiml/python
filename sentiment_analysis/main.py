from transformers import pipeline

model = pipeline("sentiment-analysis",
                 model = "nlptown/bert-base-multilingual-uncased-sentiment")

a = input("Enter your text: ")
result = model(a)
print(f"Text: {a}")
print(f"Sentiment: {result}")
