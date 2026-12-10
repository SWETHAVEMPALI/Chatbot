from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-6-luna',
                   base_url="https://us.api.openai.com/v1")

chat_history = [
    SystemMessage(content='You are a helpful assistant')
]

while True:
    user_input = input('You: ')
    chat_history.append(HumanMessage(content=user_input))
    if user_input.strip().lower() == 'exit':
        break
    # result = model.invoke(user_input)
    result = model.invoke(chat_history)
    answer = result.content
    chat_history.append(AIMessage(content=answer))
    print(f"AI: {answer}")

print(chat_history)
