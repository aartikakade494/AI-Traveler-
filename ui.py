from datetime import datetime
from typing import Any, Dict

import streamlit as st


def setup_page() -> None:
    """Configure the Streamlit page and apply global styles."""
    st.set_page_config(page_title="🌍 AI Travel Planner", layout="wide")
    st.markdown(
        """
        <style>
            .title {
                text-align: center;
                font-size: 36px;
                font-weight: bold;
                color: #ff5733;
            }
            .subtitle {
                text-align: center;
                font-size: 20px;
                color: #555;
            }
            .stSlider > div {
                background-color: #f9f9f9;
                padding: 10px;
                border-radius: 10px;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    st.markdown('<h1 class="title">✈️ AI-Powered Travel Planner</h1>', unsafe_allow_html=True)
    st.markdown(
        '<p class="subtitle">Plan your dream trip with AI! Get personalized recommendations for flights, hotels, and activities.</p>',
        unsafe_allow_html=True,
    )


def format_datetime(iso_string: str) -> str:
    try:
        dt = datetime.strptime(iso_string, "%Y-%m-%d %H:%M")
        return dt.strftime("%b-%d, %Y | %I:%M %p")  # Example: Mar-06, 2025 | 6:20 PM
    except Exception:
        return "N/A"


def render_flight_card(
    flight: Dict[str, Any],
    booking_link: str,
) -> None:
    airline_logo = flight.get("airline_logo", "")
    total_duration = flight.get("total_duration", "N/A")
    price = flight.get("price", "Not Available")

    flights_info = flight.get("flights", [{}])
    departure = flights_info[0].get("departure_airport", {})
    arrival = flights_info[-1].get("arrival_airport", {})
    airline_name = flights_info[0].get("airline", flight.get("airline", "Unknown Airline"))

    departure_time = format_datetime(departure.get("time", "N/A"))
    arrival_time = format_datetime(arrival.get("time", "N/A"))

    st.markdown(
        f"""
        <div style="
            border: 2px solid #ddd; 
            border-radius: 10px; 
            padding: 15px; 
            text-align: center;
            box-shadow: 2px 2px 10px rgba(0, 0, 0, 0.1);
            background-color: #f9f9f9;
            margin-bottom: 20px;
        ">
            <img src="{airline_logo}" width="100" alt="Flight Logo" />
            <h3 style="margin: 10px 0;">{airline_name}</h3>
            <p><strong>Departure:</strong> {departure_time}</p>
            <p><strong>Arrival:</strong> {arrival_time}</p>
            <p><strong>Duration:</strong> {total_duration} min</p>
            <h2 style="color: #008000;">💰 {price}</h2>
            <a href="{booking_link}" target="_blank" style="
                display: inline-block;
                padding: 10px 20px;
                font-size: 16px;
                font-weight: bold;
                color: #fff;
                background-color: #007bff;
                text-decoration: none;
                border-radius: 5px;
                margin-top: 10px;
            ">🔗 Book Now</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

