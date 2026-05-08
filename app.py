import streamlit as st
import os
from dotenv import load_dotenv

# Set page config
st.set_page_config(page_title="AI Data Analyst", page_icon="📊", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
    /* Global App Background */
    .stApp {
        background-color: #0E1117;
    }
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #1E2130;
    }
    /* Custom Card Style */
    .stCard {
        background-color: #1E2130;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 20px;
        border: 1px solid #2d3142;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    /* Button Hover Animations */
    .stButton>button {
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(246, 51, 102, 0.2);
    }
    /* Input & Chat styling */
    .stChatInputContainer {
        border-radius: 12px !important;
        border: 1px solid #2d3142 !important;
    }
</style>
""", unsafe_allow_html=True)

load_dotenv()

# Import modules
from modules.auth import authenticate
from modules.data_loader import load_data, get_data_stats
from modules.db_manager import init_db, save_df_to_sql, get_schema
from modules.sql_generator import generate_sql
from modules.query_executor import execute_query
from modules.visualization import generate_chart
from modules.insights import generate_insights
from modules.report_generator import convert_df_to_csv, convert_df_to_excel

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

def main():
    # Authentication
    is_authenticated, username = authenticate()
    
    if not is_authenticated:
        return
        
    st.sidebar.title(f"Welcome, {username}")
    st.sidebar.markdown("---")
    
    # Initialize DB
    conn = init_db()
    
    # Sidebar - File Upload
    st.sidebar.subheader("1. Upload Data")
    uploaded_files = st.sidebar.file_uploader("Upload CSV/Excel", type=['csv', 'xlsx', 'xls'], accept_multiple_files=True)
    
    tables_created = []
    
    if uploaded_files:
        for file in uploaded_files:
            df = load_data(file)
            if df is not None:
                table_name = file.name.split('.')[0]
                table_name = save_df_to_sql(df, table_name, conn)
                tables_created.append(table_name)
                
                # Show stats in sidebar
                stats = get_data_stats(df)
                st.sidebar.markdown(f"**{table_name} Stats:**")
                st.sidebar.text(f"Rows: {stats['rows']} | Cols: {stats['columns']}")
    
    # Main Area
    st.title("🚀 AI-Powered Conversational Data Analytics")
    st.markdown("Ask questions about your data in natural language, and AI will analyze it for you.")
    
    # Dashboard Cards
    if tables_created:
        schema = get_schema(conn, tables_created)
        st.write("### 📊 Database Schema Detected")
        st.json(schema)
        
        st.markdown("---")
        
        # Chat Interface
        st.write("### 💬 Ask Data Analyst")
        
        # Display chat history
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                
        # Chat input
        if prompt := st.chat_input("Ask a question about your data (e.g., 'What is the total sales by region?')"):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
                
            with st.chat_message("assistant"):
                with st.spinner("Generating SQL query..."):
                    sql_query = generate_sql(prompt, schema)
                    
                if sql_query.startswith("ERROR"):
                    st.error(sql_query)
                    st.session_state.messages.append({"role": "assistant", "content": sql_query})
                else:
                    st.code(sql_query, language="sql")
                    
                    with st.spinner("Executing query..."):
                        results_df, error = execute_query(sql_query, conn)
                        
                    if error:
                        st.error(f"SQL Error: {error}")
                        st.session_state.messages.append({"role": "assistant", "content": f"Failed to execute query: {error}"})
                    else:
                        st.dataframe(results_df)
                        
                        # Generate Visualizations
                        if len(results_df) > 0 and len(results_df.columns) >= 2:
                            with st.spinner("Generating visualization..."):
                                fig = generate_chart(results_df)
                                if fig:
                                    st.plotly_chart(fig, use_container_width=True)
                                    
                        # Generate Insights
                        with st.spinner("Generating AI insights..."):
                            insights = generate_insights(prompt, results_df)
                            st.info(f"💡 **AI Insight:** {insights}")
                            
                        # Export options
                        st.write("📥 Export Results")
                        col1, col2 = st.columns(2)
                        with col1:
                            csv = convert_df_to_csv(results_df)
                            st.download_button(label="Download CSV", data=csv, file_name='results.csv', mime='text/csv')
                        with col2:
                            excel = convert_df_to_excel(results_df)
                            st.download_button(label="Download Excel", data=excel, file_name='results.xlsx', mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')

                        # Save to history
                        st.session_state.messages.append({"role": "assistant", "content": f"Here is the generated SQL:\n```sql\n{sql_query}\n```\n\n💡 **Insight:** {insights}"})
    else:
        st.info("👈 Please upload a dataset to get started.")

if __name__ == "__main__":
    main()
