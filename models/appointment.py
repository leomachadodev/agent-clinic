from pydantic import BaseModel


class AppointmentCreate(BaseModel):
    name: str
    phone: str
    date: str
    service: str