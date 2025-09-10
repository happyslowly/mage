from typing import Callable, TypeVar, overload

from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.prompts import ChatPromptTemplate
from langchain.tools import tool as langchain_tool
from langchain_core.language_models import BaseChatModel
from langchain_core.tools import BaseTool
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


class Agent:
    def __init__(
        self,
        model: BaseChatModel,
        system_prompt: str,
        tools: list[BaseTool | Callable] | None = None,
    ):
        self.model = model
        self.system_prompt = system_prompt
        self.tools = tools or []

        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", "{input}"),
                ("placeholder", "{agent_scratchpad}"),
            ]
        )

        langchain_tools = []
        for tool in self.tools:
            if isinstance(tool, BaseTool):
                langchain_tools.append(tool)
            elif callable(tool):

                langchain_tools.append(langchain_tool(tool))

        if langchain_tools:
            agent = create_tool_calling_agent(model, langchain_tools, prompt)
            self.executor = AgentExecutor(agent=agent, tools=langchain_tools)
        else:
            self.executor = None

    @overload
    def invoke(self, user_prompt: str) -> str: ...

    @overload
    def invoke(self, user_prompt: str, output_type: type[T]) -> T: ...

    def invoke(self, user_prompt: str, output_type: type[T] | None = None) -> str | T:
        if self.executor:
            result = self.executor.invoke({"input": user_prompt})
            output = result.get("output", "")
        else:
            messages = [("system", self.system_prompt), ("human", user_prompt)]
            response = self.model.invoke(messages)
            output = response.content

        if output_type and issubclass(output_type, BaseModel):
            if isinstance(output, str):
                try:
                    return output_type.model_validate_json(output)
                except Exception:
                    return output_type.model_validate({"content": output})
            else:
                return output_type.model_validate(output)

        return output if isinstance(output, str) else str(output)
