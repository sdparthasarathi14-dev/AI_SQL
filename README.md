# AI-Powered Conversational Data Analytics Platform

An intelligent AI SQL Data Analyst Agent that allows users to upload datasets, automatically converts them into a SQL database, and answers natural language questions by generating and executing SQL queries. Features AI-generated insights and interactive visualizations.

## Features

1. **Dataset Upload System**: Upload CSV and Excel files. Automatically generates statistics and schema.
2. **Automatic Database Creation**: Converts uploaded data to a SQLite database.
3. **Conversational AI Query System**: Natural language to SQL query translation using Llama 3 (via Groq) and Langchain.
4. **Query Execution Engine**: Safe local SQL execution with tabular output.
5. **AI Visualization Engine**: Automatic plotly-based charts generated from query results.
6. **AI Insight Generator**: LLM-generated business insights.
7. **Dashboard Analytics**: Schema viewers, dataset statistics.
8. **Authentication**: Built-in login with `streamlit-authenticator`.
9. **Export System**: Export query results to CSV and Excel.
10. **Deployment Ready**: Dockerfile included for easy deployment.

## Installation & Setup

1. **Clone the repository**
2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Setup Environment Variables:**
   Rename `.env.example` to `.env` and add your Groq API Key:
   ```
   GROQ_API_KEY=your_api_key_here
   ```
5. **Run the App:**
   ```bash
   streamlit run app.py
   ```

## Default Login Credentials
- **Username:** admin
- **Password:** admin

## Docker Deployment
```bash
docker build -t ai-data-analyst .
docker run -p 8501:8501 --env-file .env ai-data-analyst
```
