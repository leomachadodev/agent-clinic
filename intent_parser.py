def parse_intent(message: str) -> str:
    message = message.lower().strip()

    if any(word in message for word in ["oi", "olá", "ola", "bom dia", "boa tarde"]):
        return "greeting"

    if any(word in message for word in ["cancelar", "cancela", "desmarcar"]):
        return "cancel"

    if any(word in message for word in ["remarcar", "reagendar", "mudar horário"]):
        return "reschedule"

    if any(word in message for word in ["horário", "horarios", "agenda", "disponível", "disponivel"]):
        return "availability"

    return "unknown"