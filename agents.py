from agno.agent import Agent
from agno.models.huggingface import HuggingFace
from agno.tools.serpapi import SerpApiTools

from config import SERPAPI_KEY


def create_researcher_agent() -> Agent:
    return Agent(
        name="Researcher",
        instructions=[
            "Identify the travel destination specified by the user.",
            "Gather detailed information on the destination, including climate, culture, and safety tips.",
            "Find popular attractions, landmarks, and must-visit places.",
            "Search for activities that match the user’s interests and travel style.",
            "Prioritize information from reliable sources and official travel guides.",
            "Provide well-structured summaries with key insights and recommendations.",
        ],
        model=HuggingFace(id="meta-llama/Meta-Llama-3-8B-Instruct"),
    )


def create_planner_agent() -> Agent:
    return Agent(
        name="Planner",
        instructions=[
            "Gather details about the user's travel preferences and budget.",
            "Create a detailed itinerary with scheduled activities and estimated costs.",
            "Ensure the itinerary includes transportation options and travel time estimates.",
            "Optimize the schedule for convenience and enjoyment.",
            "Present the itinerary in a structured format.",
        ],
        model=HuggingFace(id="meta-llama/Meta-Llama-3-8B-Instruct"),
    )


def create_hotel_restaurant_finder_agent() -> Agent:
    return Agent(
        name="Hotel & Restaurant Finder",
        instructions=[
            "Identify key locations in the user's travel itinerary.",
            "Search for highly rated hotels near those locations.",
            "Search for top-rated restaurants based on cuisine preferences and proximity.",
            "Prioritize results based on user preferences, ratings, and availability.",
            "Provide direct booking links or reservation options where possible.",
        ],
        model=HuggingFace(id="meta-llama/Meta-Llama-3-8B-Instruct"),
    )

