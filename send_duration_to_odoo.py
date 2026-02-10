import requests

class Kirim_Ke_Odoo:
    def execute(self, context, args=None):

        variables = (
            context.get("variables")
            or context.get("data", {}).get("variables")
            or context.get("task", {}).get("data", {}).get("variables")
            or {}
        )

        process = context.get("process_instance", {})

        username = variables.get("username")
        kegiatan = variables.get("kegiatan")

        if not username:
            raise Exception("username tidak ditemukan di context")

        if not kegiatan:
            raise Exception("kegiatan tidak ditemukan di context")

        start_in_seconds = process.get("start_in_seconds")
        updated_at_in_seconds = process.get("updated_at_in_seconds")

        if start_in_seconds is None or updated_at_in_seconds is None:
            raise Exception("Timestamp process_instance tidak ditemukan")

        resp = requests.post(
            "http://spiff_service_odoo:7030/v1/do/send_duration_to_odoo",
            json={
                "spiff__task_data": {
                    "username": username,
                    "kegiatan": kegiatan,
                    "start_in_seconds": start_in_seconds,
                    "updated_at_in_seconds": updated_at_in_seconds,
                }
            },
            timeout=30
        )

        resp.raise_for_status()

        return {
            "response": resp.json(),
            "mimetype": "application/json"
        }
