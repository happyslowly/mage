from langchain_openai import ChatOpenAI
from pydantic import SecretStr

from mage.core.config import load_config

config = load_config()
llm = ChatOpenAI(
    base_url=config.base_url,
    api_key=SecretStr(config.api_key if config.api_key else "empty"),
    model=config.model,
)
