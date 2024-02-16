import streamlit as st
import bot4


# Define a function to simulate user authentication
def authenticate(username, password):
    # For demonstration purposes, hardcoded username and password
    if username == "user" and password == "password":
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
    bot4.main()

# Main function to control the flow of the application
def main():
    if not login():
        return
    else:
        bot4.main()
        st.stop()


if __name__ == "__main__":
    main()
