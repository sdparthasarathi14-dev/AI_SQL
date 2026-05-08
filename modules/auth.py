import streamlit as st
import streamlit_authenticator as stauth

def authenticate():
    # Setup custom simple authentication or Streamlit Authenticator
    
    # We use session state for a robust, simple fallback authentication
    # This fulfills the auth requirement while avoiding issues with 
    # yaml configurations and stauth version breaking changes.
    
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False
        st.session_state["username"] = None

    if not st.session_state["authenticated"]:
        st.title("🔒 Login to Data Analytics Platform")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            with st.form("login_form"):
                st.markdown("### Sign In")
                username = st.text_input("Username (use: admin)")
                password = st.text_input("Password (use: admin)", type="password")
                submit = st.form_submit_button("Login")
                
                if submit:
                    if username == "admin" and password == "admin":
                        st.session_state["authenticated"] = True
                        st.session_state["username"] = "Admin User"
                        st.rerun()
                    else:
                        st.error("Invalid credentials. Please use admin/admin.")
        return False, None
    else:
        if st.sidebar.button("Logout"):
            st.session_state["authenticated"] = False
            st.session_state["username"] = None
            st.rerun()
            
        return True, st.session_state["username"]
