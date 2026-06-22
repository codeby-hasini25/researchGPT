from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from langchain.chains.question_answering import load_qa_chain


def create_vector_store(text):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_text(text)

    embeddings = OpenAIEmbeddings()

    vector_store = FAISS.from_texts(
        chunks,
        embedding=embeddings
    )

    return vector_store


def answer_question(vector_store, question):

    docs = vector_store.similarity_search(
        question,
        k=4
    )

    llm = ChatOpenAI(
        temperature=0,
        model="gpt-4o-mini"
    )

    chain = load_qa_chain(
        llm,
        chain_type="stuff"
    )

    response = chain.run(
        input_documents=docs,
        question=question
    )

    return response


def search_document(vector_store, query):

    results = vector_store.similarity_search(
        query,
        k=5
    )

    return results


def get_research_gap_suggestions(text):

    llm = ChatOpenAI(
        temperature=0.3,
        model="gpt-4o-mini"
    )

    prompt = f"""
    Analyze this research paper and identify:

    1. Research gaps
    2. Future work opportunities
    3. Limitations

    Research Paper:
    {text[:5000]}
    """

    response = llm.invoke(prompt)

    return response.content