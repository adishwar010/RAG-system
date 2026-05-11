import ollama

def generate_response(context, question):
    prompt = f""" 
    You are an Helpful AI Assistant.
    Asnwer the question from the given context precisely.

    Context : {context}
    Question: {question}
    Answer: 
    """
    response = ollama.chat(
        model='llama3',
        messages=[
            {
                'role':'user',
                'content':prompt
            }
        ]
    )

    return response['message']['content']