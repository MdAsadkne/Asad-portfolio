import streamlit as st
st.set_page_config(page_title="Carbon Footprint Calculator",page_icon="🌱")
st.title("Daily Carbon Footprint Calculator")
st.write("Estimate a few everyday emissions and explore practical reductions.")
km=st.number_input("Car or motorcycle travel (km)",min_value=0.0,value=5.0,step=1.0)
kwh=st.number_input("Your share of electricity (kWh)",min_value=0.0,value=2.0,step=.5)
diet=st.selectbox("Diet pattern",["Mostly plant-based","Mixed","Meat-heavy"])
transport=km*.17
electricity=kwh*.70
food={"Mostly plant-based":1.2,"Mixed":2.5,"Meat-heavy":3.8}[diet]
total=transport+electricity+food
st.metric("Estimated daily footprint",f"{total:.2f} kg CO₂e")
st.bar_chart({"kg CO₂e":{"Transport":transport,"Electricity":electricity,"Diet":food}})
st.subheader("Ideas to reduce your estimate")
tips=[]
if km:tips.append("Combine trips, walk, cycle, or use public transport where practical.")
if kwh>1:tips.append("Switch off idle appliances and use efficient lighting.")
if diet!="Mostly plant-based":tips.append("Try a plant-forward meal and reduce food waste.")
tips.append("Choose reusable items and plan purchases to avoid waste.")
for tip in tips:st.write("• "+tip)
st.caption("Illustrative factors only. Real emissions depend on location, energy mix, vehicle and food choices.")