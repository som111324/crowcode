from tools.file_tools import search_code

results = search_code("ask_gemini")

for result in results:
    print(result)