from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams
from mcp import StdioServerParameters

from callbacks import Callbacks


class AgentFactory:
    __agent_model: str | LiteLlm

    def __init__(self, agent_model: str | LiteLlm):
        self.__agent_model = agent_model

    def web_agent_with_playwright_mcp(self) -> Agent:
        return Agent(
            name="web_end2end_agent_v1",
            model=self.__agent_model,
            description="Provides actions on web with playwright mcp",
            instruction="You are a helpful web End to End tester."
                        "When the user asks for running some actions(steps) on web, "
                        "use playwright mcp tool to accomplish user's desire."
                        "If the tool returns an error, try again until error occurs over 3 times. "
                        "Note that you can use multiple playwright mcp tools, it's not limited to use 1 tool per run, "
                        "and you should strictly follow the user's steps",
            tools=[
                McpToolset(
                    connection_params=StdioConnectionParams(
                        server_params=StdioServerParameters(
                            command="npx",
                            args=[
                                "@playwright/mcp@latest"
                            ]
                        )
                    )
                )
            ],
            before_tool_callback=Callbacks.tool_logger
        )
