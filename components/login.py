import streamlit as st
from components.auth import register_user, login_user


def show_login():

    st.title("🍎 AI Food Allergy Scanner")
    st.caption("Sign in to save your allergy profile and scan history.")

    login_tab, register_tab = st.tabs(["Login", "Register"])

    # ---------- LOGIN ---------- #

    with login_tab:

        username = st.text_input(
            "Username",
            key="login_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button(
            "Login",
            use_container_width=True
        ):

            user = login_user(
                username,
                password
            )

            if user:

                st.session_state.user = {
                    "id": user[0],
                    "username": user[1]
                }

                st.rerun()

            else:

                st.error(
                    "Invalid username or password."
                )

    # ---------- REGISTER ---------- #

    with register_tab:

        new_username = st.text_input(
            "Username",
            key="register_username"
        )

        email = st.text_input(
            "Email",
            key="register_email"
        )

        new_password = st.text_input(
            "Password",
            type="password",
            key="register_password"
        )

        if st.button(
            "Create Account",
            use_container_width=True
        ):

            user = register_user(
                new_username,
                email,
                new_password
            )

            if user:

                st.session_state.user = user

                st.success("Account created! Logging you in...")

                st.rerun()

            else:

                st.error("Username or email already exists.")