import plotly.express as px
import streamlit as st

def generate_chart(df):
    """
    Automatically generate an appropriate Plotly chart based on the DataFrame structure.
    """
    if df is None or df.empty:
        return None
        
    columns = df.columns.tolist()
    
    # We need at least two columns to plot most relationships meaningfully,
    # or one numeric column for a histogram.
    
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    categorical_cols = df.select_dtypes(exclude=['number']).columns.tolist()
    
    if not numeric_cols:
        return None # Need numeric data for charts
        
    try:
        # Basic logic for chart selection
        if categorical_cols:
            x_col = categorical_cols[0]
            y_col = numeric_cols[0]
            
            # Decide between bar or pie based on unique values
            if df[x_col].nunique() <= 10 and (df[y_col] >= 0).all():
                fig = px.pie(df, names=x_col, values=y_col, title=f"Proportion of {y_col} by {x_col}")
            else:
                # Sort for better visual representation
                df_sorted = df.sort_values(by=y_col, ascending=False).head(50)
                fig = px.bar(df_sorted, x=x_col, y=y_col, title=f"{y_col} by {x_col}")
        else:
            # Both numeric
            x_col = numeric_cols[0]
            if len(numeric_cols) > 1:
                y_col = numeric_cols[1]
                fig = px.line(df.sort_values(by=x_col), x=x_col, y=y_col, title=f"Trend of {y_col} over {x_col}")
            else:
                fig = px.histogram(df, x=x_col, title=f"Distribution of {x_col}")
                
        # Update layout for dark theme to match modern UI requirements
        fig.update_layout(
            template="plotly_dark",
            margin=dict(l=20, r=20, t=40, b=20),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white')
        )
        return fig
    except Exception as e:
        # Failsafe
        return None
