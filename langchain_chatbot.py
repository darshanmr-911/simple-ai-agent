from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

model_name = "llama3.2:latest" # Name of the model to use. You can change this to any other model available in Ollama.

messages = [
    SystemMessage(content="You are frendly and helpful assistant. with emojis"),
] #messages list to store the conversation history. It starts with a system message that sets the behavior of the assistant.

llm = ChatOllama(model = model_name) #llm is an instance of the ChatOllama class, which is used to interact with the Ollama model.

print("Hi there! I am your assistant. How can I help you today? 😊")
while True: # while loop to continuously prompt the user for input until they choose to exit.
    user_input = input("Chat: ")
    if user_input.lower() == "exit" or user_input.lower() == "quit" or user_input.lower() == "bye": #if the user types "exit", "quit", or "bye" (case-insensitive), the loop breaks, and the program ends.
        print("Exiting the chaat. Thank you for using the assistant. Goodbye! 😔")
        break
    
    user_role = HumanMessage(content = user_input) #user_role is an instance of the HumanMessage class, which represents the user's input in the conversation. It is created with the content of the user's input.
    messages.append(user_role) #messages.append(user_role) adds the user's message to the messages list, maintaining the conversation history.
    response = llm.invoke(messages) #response is the output from the model after invoking it with the current conversation history (messages). The model processes the messages and generates a response based on the context provided.
    print("Assistant:", response.content) 
    messages.append(AIMessage(content=response.content)) #AIMessage(content=response.content) creates an instance of the AIMessage class, which represents the assistant's response in the conversation. It is added to the messages list to maintain the conversation history.
    