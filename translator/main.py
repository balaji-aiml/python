#pip install googletrans==4.0.0-rc1
from googletrans import Translator
import json

with open('translator/translate.json', 'r') as f:
    data = json.load(f)

translator = Translator()
a = input("Enter the text you want to translate: ")
b = input("Enter the target language (e.g.for French): ").strip().lower()
 
if b in data:
    target_language = data[b]
    translated_text = translator.translate(a, dest=target_language).text
    print(f"Translated text: {translated_text}")


elif b in data.values():
    target_language = b
    translated_text = translator.translate(a, dest=target_language).text
    print(f"Translated text: {translated_text}")
    
else:
    print("Invalid language. Please check the language name or code and try again.")
    
    