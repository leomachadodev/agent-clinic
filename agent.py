from intent_parser import parse_intent
from actions import handle_intent


def run_agent(message: str, phone: str):

    intent = parse_intent(message)

    response = handle_intent(
        intent=intent,
        message=message,
        phone=phone
    )

    return {
        "input": message,
        "phone": phone,
        "intent": intent,
        "response": response
    }