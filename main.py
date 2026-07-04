from fastapi import FastAPI

from config import settings
from services import get_system_status
from agent import run_agent
from supabase_client import supabase
from repositories.appointments import create_appointment
from repositories.appointments_queries import (
    list_appointments,
    find_appointment_by_phone
)
from models.appointment import AppointmentCreate
from llm import ask_claude
from whatsapp import router as whatsapp_router

app = FastAPI()

app.include_router(whatsapp_router)


@app.get("/")
def health():
    return {
        "status": "online",
        "openai_configurada": bool(settings.OPENAI_API_KEY),
        "anthropic_configurada": bool(settings.ANTHROPIC_API_KEY)
    }


@app.get("/status")
def status():
    return get_system_status()


@app.post("/agent")
def agent_endpoint(payload: dict):

    message = payload.get("message", "")
    phone = payload.get("phone", "")

    return run_agent(
        message=message,
        phone=phone
    )


@app.get("/supabase-test")
def supabase_test():

    data = (
        supabase
        .table("interactions")
        .select("*")
        .limit(1)
        .execute()
    )

    return data.data


@app.post("/appointment")
def new_appointment(appointment: AppointmentCreate):

    return create_appointment(
        name=appointment.name,
        phone=appointment.phone,
        date=appointment.date,
        service=appointment.service
    )


@app.get("/claude-test")
def claude_test():

    resposta = ask_claude(
        "Responda apenas com a frase: Claude conectado com sucesso."
    )

    return {
        "response": resposta
    }


@app.get("/appointments")
def get_appointments():

    try:
        data = list_appointments()

        return {
            "success": True,
            "data": data
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


@app.get("/appointments/{phone}")
def get_appointment_by_phone(phone: str):

    data = find_appointment_by_phone(phone)

    if not data:
        return {
            "success": False,
            "message": "Nenhuma consulta encontrada."
        }

    return {
        "success": True,
        "data": data
    }