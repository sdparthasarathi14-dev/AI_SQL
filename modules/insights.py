from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
import os

def generate_insights(question, df_results):
    """
    Generate business insights based on the query results using LLM.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "Please configure GROQ_API_KEY in .env to generate insights."
        
    if df_results is None or df_results.empty:
        return "No data available to generate insights."
        
    try:
        # Convert top 10 rows to string to save context window and avoid tokens limit
        data_sample = df_results.head(10).to_string()
        
        # Use a faster, smaller model for insights to reduce latency
        llm = ChatGroq(temperature=0.3, model_name="llama-3.1-8b-instant", groq_api_key=api_key)
        
        template = """
        You are an expert Data Analyst providing business insights.
        Given the user's question and the resulting data (top rows shown), generate a brief, professional summary of the insights.
        
        User Question: {question}
        Data:
        {data}
        
        Provide a concise 2-3 sentence business insight explaining these results. Focus on the most important takeaway.
        """
        
        prompt = PromptTemplate(template=template, input_variables=["question", "data"])
        chain = prompt | llm
        
        response = chain.invoke({"question": question, "data": data_sample})
        return response.content.strip()
    except Exception as e:
        return f"Could not generate insights: {str(e)}"
