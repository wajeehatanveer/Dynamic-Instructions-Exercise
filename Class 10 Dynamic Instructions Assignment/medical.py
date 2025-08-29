from agents import Agent , function_tool, trace , Runner, RunContextWrapper
from connection import config
from dotenv import load_dotenv
from pydantic import BaseModel
import asyncio
import rich

load_dotenv()

class PersonInfo(BaseModel):
    name : str
    user_level: str

PersonOne = PersonInfo(
    name = 'Wajiha',
    user_level='Medical student'
    )

async def my_dynamic_instructions(ctx: RunContextWrapper[PersonInfo], agent: Agent):
    if ctx.context.user_level == 'patient':
        return"""
           you are a Medical Consultation Agent.Your task is to Use simple, non-technical language.Explain medical terms in everyday words. Be empathetic and reassuring.
        """
    
    elif ctx.context.user_level == 'Medical student':
        return """
             you are a Medical Consultation Agent.Your task is to Use moderate medical terminology with explanations. Include learning opportunities.
        """
    
    elif ctx.context.user_level == 'Doctor':
        return """
            you are a Medical Consultation Agent.Your task is to Use full medical terminology, abbreviations, and clinical language. Be concise and professional.
        """
    

Medical_Consultation_agent = Agent(
    name = 'Medical Consultation Agent',
    instructions= my_dynamic_instructions,
)


async def main():
    with trace(""):
        result = await Runner.run(
            Medical_Consultation_agent,
            'What is Asthma?',
            run_config= config,
            context= PersonOne


        )
        rich.print(result.final_output)



if __name__ == "__main__":
    asyncio.run(main())
