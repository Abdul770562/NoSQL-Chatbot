from llm import get_llm

def generate_answer(question: str, docs):
    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"""
You are a helpful assistant.
Answer the question ONLY using the context below.

Context:
{context}

Question:
{question}

Answer:
"""

    llm = get_llm()
    return llm.invoke(prompt).content
