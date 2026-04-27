import streamlit as st
import pandas as pd

st.set_page_config(page_title="Employee Management System", page_icon="💼")

st.title("💼 Employee Management System")

# Session state to store employees
if "employees" not in st.session_state:
    st.session_state.employees = pd.DataFrame(columns=["Name", "Age", "Department", "Salary"])

menu = st.sidebar.selectbox("Menu", ["Add Employee", "View Employees", "Search Employee"])

# ➕ Add Employee
if menu == "Add Employee":
    st.subheader("Add New Employee")

    name = st.text_input("Employee Name")
    age = st.number_input("Age", 18, 60)
    dept = st.selectbox("Department", ["HR", "IT", "Finance", "Marketing"])
    salary = st.number_input("Salary", 10000, 200000)

    if st.button("Add"):
        if name == "":
            st.warning("Please enter name")
        else:
            new_data = pd.DataFrame([[name, age, dept, salary]],
                                    columns=["Name", "Age", "Department", "Salary"])
            st.session_state.employees = pd.concat(
                [st.session_state.employees, new_data], ignore_index=True
            )
            st.success("Employee Added Successfully!")

# 📋 View Employees
elif menu == "View Employees":
    st.subheader("All Employees")
    st.dataframe(st.session_state.employees)

# 🔍 Search Employee
elif menu == "Search Employee":
    st.subheader("Search Employee")

    search_name = st.text_input("Enter name to search")

    if st.button("Search"):
        result = st.session_state.employees[
            st.session_state.employees["Name"].str.contains(search_name, case=False)
        ]

        if not result.empty:
            st.dataframe(result)
        else:
            st.error("No employee found")

