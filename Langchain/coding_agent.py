from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

model_name = "llama3.2:latest"
chat = ChatOllama(model = model_name)   
message = [
    SystemMessage(content = "you are a coding assistant, you will write code in all programming languages, you will write code in a single code block, you will not write any text outside the code block, you will not explain the code, you will not add any comments to the code, you will not add any text before or after the code block, you will only write the code in a single code block.")

]
print("\nHi What can I do for You? \n")
while True:
    user_input = input("YOU: ")
    print("--------------------------------")
    if user_input.lower() in ["quit", "exit", "bye", "q"]:
        print("Thank you for using the chatbot!")
        break

    system_message = {
        "role" : "system",
        "content" : user_input
    }
    response = chat.invoke(message)
    print("BOT:", response.content)
    message.append(AIMessage(content = response.content))
    print("--------------------------------")