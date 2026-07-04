from supabase_client import supabase


def list_appointments():
    result = (
        supabase
        .table("appointments")
        .select("*")
        .execute()
    )

    return result.data


def create_appointment(name, phone, date, service):
    result = (
        supabase
        .table("appointments")
        .insert({
            "name": name,
            "phone": phone,
            "date": date,
            "service": service,
            "status": "scheduled"
        })
        .execute()
    )

    return result.data


def cancel_appointment(appointment_id: int):

    result = (
        supabase
        .table("appointments")
        .update({
            "status": "cancelled"
        })
        .eq("id", appointment_id)
        .execute()
    )

    return result.data