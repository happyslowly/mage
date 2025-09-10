from mage.agents.agent import Agent
from mage.core.template import TemplateManager
from mage.integrations.llm import llm
from mage.schemas import Plan

tm = TemplateManager()


system_prompt = tm.render("planner.j2")
task_input = "Search the web for top cafes in Rennes, France, and save a list of three with their addresses in rennes_cafes.txt."
planner = Agent(model=llm, system_prompt=system_prompt)

plan = planner.invoke(task_input, output_type=Plan)

for task in plan.tasks:
    print(task)
