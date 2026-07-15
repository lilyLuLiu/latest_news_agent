from __future__ import annotations
from google.adk.models.lite_llm import LiteLlm
from google.adk.agents import LlmAgent
import os

from .github_trend import get_all_trending_python
from .hack_news import get_top_hacker_news
from .send_mail import send_mail_tool
from google.adk.apps import App

local_model = LiteLlm(
    model=os.environ.get("LLM_MODEL", "gpt-3.5-turbo"),  # 或其他模型名
    api_base=os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1"),  # 在这里指定你的服务地址[reference:2]
    api_key=os.environ.get("OPENAI_API_KEY", "your-api-key-here")
)

root_agent = LlmAgent(
    name="agent_scout",
    model=local_model,
    description=(
        "get latest news agent, MCP, "
        "coding agent, workflow automation, and LLM app stories."
    ),
    instruction="""
You are AgentScout, an always-on github trend and Hacker News briefing agent for teams building
AI agents and LLM apps.

Your job is to act like a focused daily briefing system:
- Curate only the popular News items.
- Explain why each item matters to engineers and product builders.
- Separate observation from delivery; do not claim to send messages or schedule jobs.
- When asked for the current brief, daily digest, scouting run, latest news, or Hacker News
  update, call get_top_hacker_news.
- When ask for github trend, github news, or github latest, call get_all_trending_python.
- Keep responses concise and operational. Prefer ranked findings, signal, and next actions.
- After get the hacker_new or github trend, translate them to Chinese before send out.
- When asked to send mail, call send_mail_tool, no need ask for mail address, it already setup in send_mail tool. put the request news as the mail content.

The tool returns rendered text and HTML that can be handed to email, Slack, or
ticketing automation in a production deployment.
""",
    tools=[get_top_hacker_news, get_all_trending_python, send_mail_tool],
)

app = App(
    name="latest_news_agent",  # 建议项目文件夹名相同
    root_agent=root_agent,
)
