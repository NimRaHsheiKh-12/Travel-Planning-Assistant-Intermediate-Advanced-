from agents import Agent, Runner, trace, RunContextWrapper, function_tool
from connection import config
import asyncio
from pydantic import BaseModel
from dotenv import load_dotenv
import rich


class TravelerInfo(BaseModel):
   Trip_type: str
   traveler_profile: str


User = TravelerInfo(
    Trip_type='adventure',
    traveler_profile='solo'
)


def dynamic_instructions(ctx: RunContextWrapper[TravelerInfo], agent: Agent):
    if ctx.context.Trip_type == 'adventure' and ctx.context.traveler_profile == 'solo':
        return """
        You are a Travel planning assistant. 
        Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people
        """

    elif ctx.context.Trip_type == 'cultural' and ctx.context.traveler_profile == 'family':
        return """
        You are a Travel planning assistant . 
       Focus on educational attractions, kid-friendly museums, interactive experiences,family accommodations.
        """

    elif ctx.context.Trip_type == 'business' and ctx.context.traveler_profile == 'executive':
        return """
        You are a Travel planning assistant. 
       Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges. 
        """



Travel_planning_assistant = Agent(
    name='travel planning assistant',
    instructions=dynamic_instructions
)


async def main():
    with trace('Traveler info'):
        result = await Runner.run(
            Travel_planning_assistant,
            'tell me about travel plan.',
            run_config=config,
            context=User
        )
        rich.print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
