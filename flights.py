from typing import Any, Dict, List

from serpapi import GoogleSearch

from config import SERPAPI_KEY


def build_flight_search_params(
    source: str,
    destination: str,
    departure_date,
    return_date,
    currency: str = "INR",
    language: str = "en",
) -> Dict[str, Any]:
    return {
        "engine": "google_flights",
        "departure_id": source,
        "arrival_id": destination,
        "outbound_date": str(departure_date),
        "return_date": str(return_date),
        "currency": currency,
        "hl": language,
        "api_key": SERPAPI_KEY,
    }


def fetch_flights(
    source: str,
    destination: str,
    departure_date,
    return_date,
) -> Dict[str, Any]:
    """Fetch raw flight data from SerpAPI."""
    params = build_flight_search_params(source, destination, departure_date, return_date)
    search = GoogleSearch(params)
    results = search.get_dict()
    return results or {}


def extract_cheapest_flights(flight_data: Dict[str, Any], limit: int = 3) -> List[Dict[str, Any]]:
    """Extract the top N cheapest flights from the SerpAPI response."""
    best_flights = flight_data.get("best_flights", []) or []
    sorted_flights = sorted(best_flights, key=lambda x: x.get("price", float("inf")))[:limit]
    return sorted_flights


def get_booking_link_for_flight(
    flight: Dict[str, Any],
    base_params: Dict[str, Any],
) -> str:
    """Retrieve a Google Flights booking link for a given flight, if available."""
    departure_token = flight.get("departure_token")
    if not departure_token:
        return "#"

    params_with_token = {
        **base_params,
        "departure_token": departure_token,
    }
    search_with_token = GoogleSearch(params_with_token)
    results_with_booking = search_with_token.get_dict() or {}
    best_flights_with_booking = results_with_booking.get("best_flights") or []
    if not best_flights_with_booking:
        return "#"

    booking_token = best_flights_with_booking[0].get("booking_token")
    if not booking_token:
        return "#"

    return f"https://www.google.com/travel/flights?tfs={booking_token}"

