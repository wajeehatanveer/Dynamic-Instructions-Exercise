from agents import Agent , function_tool, trace , Runner, RunContextWrapper
from connection import config
from dotenv import load_dotenv
from pydantic import BaseModel
import asyncio
import rich

load_dotenv()

class TravellerInfo(BaseModel):
    trip_type : str
    traveler_profile: str


Traveller = TravellerInfo(
    trip_type = 'Adventure',
    traveler_profile= 'Solo'   
)

async def my_dynamic_instructions(ctx: RunContextWrapper[TravellerInfo], agent: Agent):
    if ctx.context.trip_type == 'Adventure' and ctx.context.traveler_profile == 'Solo':
        return"""
            you are a Travel planning Agent.Your task is to Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people.
        """
    
    elif ctx.context.trip_type == 'Cultural ' and ctx.context.traveler_profile == 'Family':
        return """
            you are a Travel planning Agent.Your task is to Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations.
        """
    
    elif ctx.context.trip_type == 'Business' and ctx.context.traveler_profile == 'Executive':
        return """
            you are a Travel planning Agent.Your task is to Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges. 
        """
    
Travel_planning_agent = Agent(
    name = 'Travel planning Agent',
    instructions= my_dynamic_instructions,
)

async def main():
    with trace("Travel Planning Agent"):
        result = await Runner.run(
            Travel_planning_agent,
            'suggest me Some solo trips for adventure?',
            run_config= config,
            context= Traveller

        )
        rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
