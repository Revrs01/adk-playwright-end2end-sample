import asyncio
import logging
import os
from logging import Logger

from dotenv import load_dotenv
from google.adk import Runner
from google.adk.models.lite_llm import LiteLlm
from google.adk.sessions import InMemorySessionService, Session

from src.agentFactory import AgentFactory
from src.conf.logger_config import LoggerConfig


class AppConfig:
    __logger: Logger
    agentFactory: AgentFactory
    model: str | LiteLlm
    runner: Runner
    session: Session
    session_service: InMemorySessionService

    APP_NAME = os.getenv("APP_NAME")

    user_id = "user_1"
    session_id = "session_001"

    def __init__(self, model: str | LiteLlm = "gemini-2.0-flash"):
        load_dotenv()
        assert model != "" or model is not None

        self.model = model
        self.agentFactory = AgentFactory(model)
        self.session_service = InMemorySessionService()
        self.__logger = LoggerConfig("app_config").get_logger()

        try:
            self.__logger.info(f"Model {model} is used.")
            asyncio.run(self.__build_session())
        except Exception as e:
            logging.error(e)

    async def __build_session(self):
        self.session = await self.session_service.create_session(
            app_name=self.APP_NAME,
            user_id=self.user_id,
            session_id=self.session_id
        )
        logging.info(
            f"Session created: App='{self.APP_NAME}', User='{self.user_id}', Session='{self.session_id}'")
