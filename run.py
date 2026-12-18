import sys
import asyncio
import argparse

from dotenv import load_dotenv

from llama_index.utils.workflow import draw_all_possible_flows
from llama_index.llms.openai import OpenAI

from workflow import PresenterWorkflow  

async def main():
    load_dotenv()
    parser = argparse.ArgumentParser(
        description="Presenter - Create beautiful presentations using AI.",
        usage="python run.py <topic> [-h]",
    )
    parser.add_argument("topic", type=str, help="The topic of the presentation")

    args = parser.parse_args()
    llm = OpenAI(model="gpt-4o-mini")
    workflow = PresenterWorkflow(llm=llm, verbose=False, timeout=240.0)
    # draw_all_possible_flows(workflow, filename="workflow.html")
    topic = args.topic
    presentation_dir = await workflow.run(query=topic)

if __name__ == "__main__":
    asyncio.run(main())