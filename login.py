import streamlit as st
# import bot4


# Define a function to simulate user authentication
def authenticate(username, password):
    # For demonstration purposes, hardcoded username and password
    if username == "test" and password == "test":
        return True
    else:
        return False

# Define the login page
def login():
    st.title("Login")
    
    username = st.text_input("Username", key="username_input")
    password = st.text_input("Password", type="password", key="password_input")

    if st.button("Login",key="login"):
        if authenticate(username, password):
            st.success("Login Successful!")
            return True
        else:
            st.error("Invalid Username or Password")
            return False

# Define the redirected page
def redirected_page():
    st.switch_page("Pages/bot4.py") 

# Main function to control the flow of the application
def main():
    if not login():
        return
    else:
        redirected_page()


if __name__ == "__main__":
    main()
