from agents import Agent, Runner , RunContextWrapper, trace, function_tool
from dotenv import load_dotenv
import asyncio
from connection import config
from pydantic import BaseModel


load_dotenv()


class PassengerInfo(BaseModel):
    seat_preference: str
    travel_experience: str

Passenger = PassengerInfo(
    seat_preference = "Window",
    travel_experience = "First time"

)

async def my_dynamic_instruction(ctx: RunContextWrapper[PassengerInfo] , agent:Agent):
    if ctx.context.seat_preference == "Window" and ctx.context.travel_experience == "First time":
        return"""
            You are Airline seat preference Agent.Your task is to Explain window benefits, mention scenic views, reassure about flight experience.
        """
    elif ctx.context.seat_preference == "Middle" and ctx.context.travel_experience == "Frequent":
        return"""
            You are Airline seat preference Agent.Your task is to Acknowledge the compromise, suggest strategies, offer alternatives.
        """
    elif ctx.context.seat_preference == "Any" and ctx.context.travel_experience == "Premium":
        return"""
            You are Airline seat preference Agent.Your task is to Highlight luxury options, upgrades, priority boarding.
        """
    
Seat_preference_Agent = Agent(
    name= "Seat Preference Agent",
    instructions=my_dynamic_instruction,
)

async def main():
    with trace("Airline seat Preference Agent"):
        result = await Runner.run(
            Seat_preference_Agent,
            'Is it safe for a first-time flyer to sit near the window?',
            run_config= config,
            context = Passenger
        )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
