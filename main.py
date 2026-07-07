from langchain_ollama.llms import OllamaLLM
from langchain.prompts import ChatPromptTemplate

from vector import retriever

model = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering questions about a pizza restaurant.
Here are some relevant reviews: {reviews}
Here is the question to answer: {question}
"""
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print("\n\n--- Pizza Restaurant Q&A ---")
    question = input("Enter your question (or 'exit' to quit): ")
    print("\n\n")

    if question.lower() == 'exit':
        break

    reviews = retriever.invoke(question)
    results = chain.invoke({
        "reviews": reviews,
        "question": question
    })

    print(results)
