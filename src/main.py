import asyncio
import logging

from google.adk import Runner
from google.adk.models.lite_llm import LiteLlm
from google.genai import types

from conf.app_config import AppConfig
from conf.logger_config import LoggerConfig
from tasks.end2end import End2End

logger = logging.getLogger("main")

ollama_model = LiteLlm(
    model="ollama_chat/qwen3:30b",
)

# app_config = AppConfig()  # this will use gemini-2.0-flash in default
app_config = AppConfig(ollama_model)  # this will use ollama model
web_agent = app_config.agentFactory.web_agent_with_playwright_mcp()


async def run_end2end_agent(tasks: str):
    runner = await get_runner()

    await call_agent_async(tasks,
                           runner=runner,
                           user_id=app_config.user_id,
                           session_id=app_config.session_id)


async def get_runner() -> Runner:
    return Runner(
        agent=web_agent,
        app_name=app_config.APP_NAME,
        session_service=app_config.session_service
    )


async def call_agent_async(query: str, runner, user_id, session_id):
    """Sends a query to the agent and prints the final response."""
    content = types.Content(role='user', parts=[types.Part(text=query)])

    runner_generator = runner.run_async(user_id=user_id, session_id=session_id, new_message=content)

    try:
        async for event in runner_generator:
            if event.is_final_response():
                logger.info(f"event: {event}")
                if event.content and event.content.parts:
                    logger.info(f"<<< Agent Response: {event.content.parts[0].text}")
                elif event.actions and event.actions.escalate:
                    logger.error(f"Agent escalated: {event.error_message or 'No specific message.'}")
    finally:
        await runner_generator.aclose()


if __name__ == "__main__":
    logger = LoggerConfig("main").get_logger()

    try:
        asyncio.run(run_end2end_agent(End2End.rakuten_co_jp_playaround))
        # asyncio.run(run_end2end_agent(End2End.rakuten_co_jp_hover_and_click))
        # asyncio.run(run_end2end_agent(End2End.www_google_com_use_search_box_summarize_first_website))
    except Exception as e:
        logger.error(f"An error occurred: {e}")
