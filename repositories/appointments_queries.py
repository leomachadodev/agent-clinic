from supabase_client import supabase


def list_appointments():

    data = (
        supabase
        .table("appointments")
        .select("*")
        .order("date")
        .execute()
    )

    return data.data

def find_appointment_by_phone(phone: str):

    data = (
        supabase
        .table("appointments")
        .select("*")
        .eq("phone", phone)
        .eq("status", "scheduled")
        .limit(1)
        .execute()
    )

    if not data.data:
        return None

    return data.data[0]
