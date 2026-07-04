from repositories.appointments import cancel_appointment
from repositories.appointments_queries import (
    list_appointments,
    find_appointment_by_phone
)


def handle_intent(
    intent: str,
    message: str,
    phone: str
):

    if intent == "cancel":

        appointment = find_appointment_by_phone(phone)

        if not appointment:
            return "Nenhuma consulta encontrada."

        cancel_appointment(appointment["id"])

        return f"Consulta #{appointment['id']} cancelada com sucesso."

    if intent == "availability":

        appointments = list_appointments()

        return {
            "total_consultas": len(appointments),
            "consultas": appointments
        }

    if intent == "greeting":
        return "Olá! Como posso ajudar?"

    if intent == "reschedule":
        return "Remarcação será implementada."

    return "Não entendi sua solicitação."