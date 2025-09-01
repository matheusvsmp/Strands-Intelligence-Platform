from strands import Agent
from strands.models import BedrockModel
from src import config  
from src.tools import all_tools

def create_specialized_agent():
    """
    Cria e configura uma instância de agente especializado com base
    nas configurações do arquivo .env.
    """
    llm = BedrockModel(
        model_id="anthropic.claude-3-sonnet-v1:0",
        region_name=config.AWS_REGION_NAME,
        profile_name=config.AWS_PROFILE,
        temperature=config.TEMPERATURE,
        max_tokens=config.MAX_TOKENS,
        top_p=config.TOP_P
    )

    agent = Agent(
        model=llm,
        system_prompt=config.SYSTEM_PROMPT,
        tools=all_tools,
    )

    return agent