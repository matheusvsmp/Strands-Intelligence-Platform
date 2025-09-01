import os
from dotenv import load_dotenv

load_dotenv()

AWS_REGION_NAME = os.getenv("AWS_REGION_NAME")
AWS_PROFILE = os.getenv("AWS_PROFILE")

MODEL_ID = os.getenv("MODEL_ID","anthropic.claude-3-5-sonnet-20240620-v1:0")

MAX_TOKENS = os.getenv("MAX_TOKENS",1024)
TEMPERATURE = os.getenv("TEMPERATURE",0.1)
TOP_P = os.getenv("TOP_P",0.9)

SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT","Você é um assistente de IA que responde perguntas de forma clara e objetiva.")







