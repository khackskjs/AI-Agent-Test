from google.adk.agents.llm_agent import Agent

def greet_user() -> str:
  """Returns a friendly greeting message."""
  return "안녕하세요!"

root_agent = Agent(
    model='gemini-2.5-flash-lite',
    name='hello_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools=[greet_user],
)
