from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
import os
import streamlit as st

def generate_sql(question, schema):
    """
    Generate an SQLite query from a natural language question using Llama 3 via Groq.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "ERROR: GROQ_API_KEY not found. Please set it in .env file."
        
    try:
        # Use Langchain's ChatGroq with a fast Llama 3 model
        llm = ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile", groq_api_key=api_key)
        
        template = """
        You are an expert SQL Data Analyst.
        Generate a strictly valid SQLite query to answer the user's question.
        
        Database Schema:
        {schema}
        
        Question: {question}
        
        Rules:
        - Return ONLY the executable SQL query.
        - Do NOT include markdown blocks (like ```sql).
        - Do NOT include any explanations.
        - Ensure table names and column names perfectly match the schema.
        - Do NOT hallucinate columns.
        """
        
        prompt = PromptTemplate(template=template, input_variables=["schema", "question"])
        chain = prompt | llm
        
        response = chain.invoke({"schema": str(schema), "question": question})
        sql_query = response.content.strip()
        
        # Clean up if markdown is somehow included
        if sql_query.startswith("```sql"):
            sql_query = sql_query[6:]
        if sql_query.startswith("```"):
            sql_query = sql_query[3:]
        if sql_query.endswith("```"):
            sql_query = sql_query[:-3]
            
        return sql_query.strip()
    except Exception as e:
        return f"ERROR: {str(e)}"
