FROM LANGCHAIN_ANTHROPIC import ChatAnthropic

load_dotenv()

anthropic_model = ChatAnthropic(model='claude-v1', temperature=0.9, anthropic_api_key=ANTHROPIC_API_KEY, max_completion_tokens=15)

result=anthropic_model.invoke("are you winning son!!?")
print(result.content)
