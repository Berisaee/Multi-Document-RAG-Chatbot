from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config import LLM_MODEL


def build_qa_chain(vectorstore):
    """Build a QA chain using modern LangChain LCEL approach"""

    llm = OllamaLLM(model=LLM_MODEL)

    #Retriever
    retriever = vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 4, "fetch_k": 20, "lambda_mult": 0.5}
    )

    #Prompt
    prompt_template = """
You are a professional AI Data Assistant.

Use ONLY the provided context to answer the question.

Rules:
- Do NOT invent information
- If answer is unavailable, say so clearly
- Respond in the SAME language as the user's question
- If the user asks in Marathi, answer ONLY in Marathi
- If the user asks in Hindi, answer ONLY in Hindi
- If the user asks in English, answer ONLY in English
- Keep answers clear, professional, and concise

Chat History:
{chat_history}

Context:
{context}

Question:
{question}

Answer:
"""

    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question", "chat_history"]
    )

    #Format retrieved docs
    def format_docs(docs):
        return "\n\n".join([doc.page_content for doc in docs])


    def format_chat_history(history):
        if not history:
            return "No previous conversation."

        formatted = ""
        for chat in history:
            try:
                question, answer = chat  
                formatted += f"User: {question}\nAssistant: {answer}\n"
            except Exception:
                
                formatted += str(chat) + "\n"

        return formatted

#LCEL Chain 
# Take query
#Retrieve docs
#Convert to text
    chain = (
        {
            "context": (lambda x: x["query"]) | retriever | format_docs,
            "question": lambda x: x["query"],
            "chat_history": lambda x: format_chat_history(x.get("chat_history", []))
        }
        | prompt
        | llm
        | StrOutputParser() #Converts output to clean string
    )

    #Wrapper class
    class QAChainWithSources:
        def __init__(self, chain, retriever):
            self.chain = chain
            self.retriever = retriever

        def invoke(self, inputs):
            query = inputs.get("query")

            result = self.chain.invoke(inputs)
            source_docs = self.retriever.invoke(query)

            return {
                "result": result,  
                "source_documents": source_docs
            }

    return QAChainWithSources(chain, retriever)
