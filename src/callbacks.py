from typing import Optional, Any, Dict

from google.adk.tools import BaseTool, ToolContext

from conf.logger_config import LoggerConfig

logger = LoggerConfig("callbacks").get_logger()


class Callbacks:
    @staticmethod
    def tool_logger(tool: BaseTool, args: Dict[str, Any], tool_context: ToolContext) -> Optional[Dict]:
        """list what tool is used before actually calling the tool"""
        agent_name = tool_context.agent_name
        tool_name = tool.name
        logger.info(f"[Callback] Before tool call for tool '{tool_name}' in agent '{agent_name}' with args '{args}'")
