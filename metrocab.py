import streamlit as st
name = st.text_input("Name")
mobile = st.text_input("Mobile Number")
stations = ["Select","JNTUH","KPHB","MGBS","AMEERPET","JBS"]
from_station = st.selectbox("From station",stations)
to_station = st.selectbox("To station",stations)
tickets = st.number_input("Tickets",min_value=1,value=1)
cab_required = st.radio("Do you require a cab?",["Yes", "No"],index=None)
if cab_required == "Yes":
     destination = st.text_input("Final Destination")
     if st.button("book"):
          st.subheader("metro Ticket Details")
          st.write("Name:",name)
          st.write("Mobile Number:",mobile)
          st.write("From Station",from_station)
          st.write("To Station",to_station)
          st.write("Tickets:",tickets)
     if cab_required =="Yes":
          st.subheader("Cab Details")
          st.write("Pickup",to_station)
          st.write("Drop",destination)
     else:
          st.write("Can Not Required)")
