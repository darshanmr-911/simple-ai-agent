from langchain_ollama import ChatOllama

model_name = "llama3.2:latest" 

temperatures = [0, 0.5, 1, 2] # List of temperature values to iterate through.

for temp in temperatures: # Loop through each temperature value in the list.
    llm = ChatOllama(model = model_name, temperature = temp) # Create an instance of ChatOllama with the current temperature value.
    response = llm.invoke("What is AI?") # Invoke the model with a sample question.
    print(f"Temperature: {temp}, Response: {response.content}") # Print the temperature value and the corresponding response from the model.


