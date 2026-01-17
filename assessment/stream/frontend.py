import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

if "login" not in st.session_state:
    st.session_state.login = False

if "token" not in st.session_state:
    st.session_state.token = ""

if not st.session_state.login:

    st.title("Login Page")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        res = requests.post(BASE_URL + "/login",
            json={
                "email": email,
                "password": password})
        data = res.json()

        if "access_token" in data:
            st.session_state.login = True
            st.session_state.token = data["access_token"]
            st.success("Login Success")
            st.rerun()
        else:
            st.error("Invalid Login")
else:
    st.title("Task Management")
    headers = {"Authorization": "Bearer " + st.session_state.token}
    st.subheader("Create Task")
    title = st.text_input("Title")
    description = st.text_area("Description")
    due_date = st.text_input("Due Date")
    priority = st.selectbox("Priority", ["Low", "Medium", "High"])

    if st.button("Create Task"):
        requests.post(BASE_URL + "/task",
            json={
                "title": title,
                "describtion": description, 
                "due_date": due_date,
                "priority": priority},headers=headers)
        st.success("Task Created")
        st.rerun()
    st.markdown("-----")

    st.subheader("Task List")
    res = requests.get(BASE_URL + "/get-tasks", headers=headers)
    if res.status_code == 200:
        tasks = res.json()
        for task in tasks:
            st.write("ID :", task["id"])
            st.write("Title :", task["title"])
            st.write("Description :", task["describtion"])
            st.write("Priority :", task["priority"])
            st.write("Status :", task["status"])

            if st.button(
                "Mark Completed " + str(task["id"]),
                key="update_" + str(task["id"])):
                requests.put(BASE_URL + "/update-tasks/" + str(task["id"]),
                    json={
                        "title": task["title"],
                        "describtion": task["describtion"],
                        "priority": task["priority"],
                        "status": "Completed"},headers=headers)
                st.success("Updated Task")
                st.rerun()
            if st.button(
                "Delete " + str(task["id"]),
                key="delete_" + str(task["id"])):
                requests.delete(BASE_URL + "/delete-tasks/" + str(task["id"]),headers=headers)
                st.warning("Deleted Task")
                st.rerun()
            st.markdown("------")

    if st.button("Logout"):
        st.session_state.login = False
        st.session_state.token = ""
        st.success("Log Out")
        st.rerun()
