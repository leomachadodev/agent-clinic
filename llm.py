from anthropic import Anthropic
from config import settings

client = Anthropic(
    api_key=settings.ANTHROPIC_API_KEY
)


def ask_claude(prompt: str) -> str:
    response = client.messages.create(
       model="claude-3-5-sonnet-latest",
        max_tokens=300,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.content[0].text