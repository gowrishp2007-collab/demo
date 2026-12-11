import streamlit as st
st.title("Student Welcome Application")
st.write(" Welcome to our Kongu Arts and Science college!")
name=st.text_input("Enter your name:")
if True:
    if  name!= "":
       st.success("Welcome, " + name )
    else:
       st.warning("Please enter your name and click Submit.")
roll=st.text_input("Enter your roll number:")
if  roll!= "":
    if roll:
        st.success("Your roll number is: " + roll)
    else:
        st.warning("Please enter your roll number and click Submit.")
department=st.text_input("Enter your department:")
if department!= "":
    if department:
        st.success("Your department is: " + department)
    else:
        st.warning("Please enter your department and click Submit.")
dob=st.date_input("Enter your date of birth:")
if dob!= "":
    if dob:
        st.success("Your date of birth is: " + str(dob))
    else:
        st.warning("Please enter your date of birth and click Submit.")
if st.button("Submit the information"):
    if name and roll and department and dob!= "":
        st.success("Thank you for submitting your information!")
    else:
        st.warning("Please fill in all the fields and click Submit.")