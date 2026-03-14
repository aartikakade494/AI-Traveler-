import json

import streamlit as st

from agents import (
    create_hotel_restaurant_finder_agent,
    create_planner_agent,
    create_researcher_agent,
)
from config import SERPAPI_KEY
from flights import (
    build_flight_search_params,
    extract_cheapest_flights,
    fetch_flights,
    get_booking_link_for_flight,
)
from ui import render_flight_card, render_header, setup_page


# Set up Streamlit UI with a travel-friendly theme
setup_page()
render_header()

# User Inputs Section
st.markdown("### 🌍 Where are you headed?")
source = st.text_input("🛫 Departure City (IATA Code):", "BOM")  # Example: BOM for Mumbai
destination = st.text_input("🛬 Destination (IATA Code):", "DEL")  # Example: DEL for Delhi

st.markdown("### 📅 Plan Your Adventure")
num_days = st.slider("🕒 Trip Duration (days):", 1, 14, 5)
travel_theme = st.selectbox(
    "🎭 Select Your Travel Theme:",
    ["💑 Couple Getaway", "👨‍👩‍👧‍👦 Family Vacation", "🏔️ Adventure Trip", "🧳 Solo Exploration"]
)

# Divider for aesthetics
st.markdown("---")

st.markdown(
    f"""
    <div style="
        text-align: center; 
        padding: 15px; 
        background-color: #ffecd1; 
        border-radius: 10px; 
        margin-top: 20px;
    ">
        <h3>🌟 Your {travel_theme} to {destination} is about to begin! 🌟</h3>
        <p>Let's find the best flights, stays, and experiences for your unforgettable journey.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

activity_preferences = st.text_area(
    "🌍 What activities do you enjoy? (e.g., relaxing on the beach, exploring historical sites, nightlife, adventure)",
    "Relaxing on the beach, exploring historical sites"
)

departure_date = st.date_input("Departure Date")
return_date = st.date_input("Return Date")

# Sidebar Setup
st.sidebar.title("🌎 Travel Assistant")
st.sidebar.subheader("Personalize Your Trip")

# Travel Preferences
budget = st.sidebar.radio("💰 Budget Preference:", ["Economy", "Standard", "Luxury"])
flight_class = st.sidebar.radio("✈️ Flight Class:", ["Economy", "Business", "First Class"])
hotel_rating = st.sidebar.selectbox("🏨 Preferred Hotel Rating:", ["Any", "3⭐", "4⭐", "5⭐"])

# Packing Checklist
st.sidebar.subheader("🎒 Packing Checklist")
packing_list = {
    "👕 Clothes": True,
    "🩴 Comfortable Footwear": True,
    "🕶️ Sunglasses & Sunscreen": False,
    "📖 Travel Guidebook": False,
    "💊 Medications & First-Aid": True
}
for item, checked in packing_list.items():
    st.sidebar.checkbox(item, value=checked)

# Travel Essentials
st.sidebar.subheader("🛂 Travel Essentials")
visa_required = st.sidebar.checkbox("🛃 Check Visa Requirements")
travel_insurance = st.sidebar.checkbox("🛡️ Get Travel Insurance")
currency_converter = st.sidebar.checkbox("💱 Currency Exchange Rates")

# Shared flight params and agents
base_flight_params = build_flight_search_params(
    source=source,
    destination=destination,
    departure_date=departure_date,
    return_date=return_date,
)

researcher = create_researcher_agent()
planner = create_planner_agent()
hotel_restaurant_finder = create_hotel_restaurant_finder_agent()

# Generate Travel Plan
if st.button("🚀 Generate Travel Plan"):
    with st.spinner("✈️ Fetching best flight options..."):
        flight_data = fetch_flights(source, destination, departure_date, return_date)
        cheapest_flights = extract_cheapest_flights(flight_data)

    # AI Processing
    research_text = None
    hotels_text = None
    itinerary_text = None

    with st.spinner("🔍 Researching best attractions & activities..."):
        research_prompt = (
            f"Research the best attractions and activities in {destination} for a {num_days}-day {travel_theme.lower()} trip. "
            f"The traveler enjoys: {activity_preferences}. Budget: {budget}. Flight Class: {flight_class}. "
            f"Hotel Rating: {hotel_rating}. Visa Requirement: {visa_required}. Travel Insurance: {travel_insurance}."
        )
        try:
            research_results = researcher.run(research_prompt, stream=False)
            raw = getattr(research_results, "content", str(research_results))
            # If Gemini returns a NOT_FOUND JSON error, treat it as a failure
            if isinstance(raw, str) and '"status": "NOT_FOUND"' in raw:
                raise RuntimeError(raw)
            research_text = raw
        except Exception:
            st.error("Could not get AI research details. Please check your Gemini API key and enabled models.")

    with st.spinner("🏨 Searching for hotels & restaurants..."):
        hotel_restaurant_prompt = (
            f"Find the best hotels and restaurants near popular attractions in {destination} for a {travel_theme.lower()} trip. "
            f"Budget: {budget}. Hotel Rating: {hotel_rating}. Preferred activities: {activity_preferences}."
        )
        try:
            hotel_restaurant_results = hotel_restaurant_finder.run(hotel_restaurant_prompt, stream=False)
            raw = getattr(hotel_restaurant_results, "content", str(hotel_restaurant_results))
            if isinstance(raw, str) and '"status": "NOT_FOUND"' in raw:
                raise RuntimeError(raw)
            hotels_text = raw
        except Exception:
            hotels_text = None
            st.error("Could not get AI hotel & restaurant suggestions. Please check your Gemini API configuration.")

    with st.spinner("🗺️ Creating your personalized itinerary..."):
        if research_text is not None and hotels_text is not None:
            planning_prompt = (
                f"Based on the following data, create a {num_days}-day itinerary for a {travel_theme.lower()} trip to {destination}. "
                f"The traveler enjoys: {activity_preferences}. Budget: {budget}. Flight Class: {flight_class}. Hotel Rating: {hotel_rating}. "
                f"Visa Requirement: {visa_required}. Travel Insurance: {travel_insurance}. Research: {research_text}. "
                f"Flights: {json.dumps(cheapest_flights)}. Hotels & Restaurants: {hotels_text}."
            )
            try:
                itinerary = planner.run(planning_prompt, stream=False)
                raw = getattr(itinerary, "content", str(itinerary))
                if isinstance(raw, str) and '"status": "NOT_FOUND"' in raw:
                    raise RuntimeError(raw)
                itinerary_text = raw
            except Exception:
                itinerary_text = None
                st.error("Could not generate AI itinerary. Please verify your Gemini API access.")

    # Display Results
    st.subheader("✈️ Cheapest Flight Options")
    if cheapest_flights:
        cols = st.columns(len(cheapest_flights))
        for idx, flight in enumerate(cheapest_flights):
            with cols[idx]:
                booking_link = get_booking_link_for_flight(flight, base_flight_params)
                render_flight_card(flight, booking_link)
    else:
        st.warning("⚠️ No flight data available.")

    st.subheader("🏨 Hotels & Restaurants")
    if hotels_text:
        st.write(hotels_text)
    else:
        st.info("AI-powered hotel & restaurant suggestions are currently unavailable. Flights are still shown above.")

    st.subheader("🗺️ Your Personalized Itinerary")
    if itinerary_text:
        st.write(itinerary_text)
    else:
        st.info("AI itinerary generation is currently unavailable due to Gemini API configuration issues.")

    st.success("✅ Travel plan generated successfully!")