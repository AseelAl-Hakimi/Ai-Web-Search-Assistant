from elevenlabs.conversational_ai.conversation import ClientTools  
from langchain_community.tools import DuckDuckGoSearchRun

def searchWeb(parameters):
    query = parameters.get("query")
    results = DuckDuckGoSearchRun(query=query)
    return results

def save_to_txt(parameters):
    print("✅ save_to_txt CALLED:", parameters)

    filename = parameters.get("filename") or "output.txt"
    data = parameters.get("data") or ""

    with open(filename, "a", encoding="utf-8") as f:
        f.write(str(data) + "\n")

    return f"Saved to {filename}"


client_tools = ClientTools()
client_tools.register("searchweb", searchWeb)
client_tools.register("saveToTxt", save_to_txt)