import requests
import logging
import json
import time

logging.basicConfig(level=logging.INFO)


class Kirim_Ke_Odoo:
    def execute(self, operator_input, task_data):

        logging.info("========== START Kirim_Ke_Odoo ==========")
        logging.info("FULL TASK_DATA:")
        logging.info(json.dumps(task_data, indent=2))

        # =========================================================
        # 1️⃣ AMBIL VARIABLES
        # =========================================================
        variables = task_data.get("variables", {})

        username = variables.get("username")
        kegiatan = variables.get("kegiatan")

        logging.info(f"USERNAME: {username}")
        logging.info(f"KEGIATAN: {kegiatan}")

        if not username:
            raise Exception("username tidak ditemukan")

        if not kegiatan:
            raise Exception("kegiatan tidak ditemukan")

        # =========================================================
        # 2️⃣ SET TIMESTAMP (AMAN DARI InvalidDuration)
        # =========================================================
        updated_at_in_seconds = int(time.time())

        # pastikan start lebih kecil dari updated
        start_in_seconds = updated_at_in_seconds - 10  # selisih 10 detik

        if start_in_seconds >= updated_at_in_seconds:
            start_in_seconds = updated_at_in_seconds - 1

        logging.info(f"START: {start_in_seconds}")
        logging.info(f"UPDATED: {updated_at_in_seconds}")

        # =========================================================
        # 3️⃣ KIRIM KE SERVICE ODOO
        # =========================================================
        payload = {
            "spiff__task_data": {
                "username": username,
                "kegiatan": kegiatan,
                "start_in_seconds": start_in_seconds,
                "updated_at_in_seconds": updated_at_in_seconds,
            }
        }

        logging.info("Payload ke spiff_service_odoo:")
        logging.info(json.dumps(payload, indent=2))

        resp = requests.post(
            "http://spiff_service_odoo:7030/v1/do/send_duration_to_odoo",
            json=payload,
            timeout=30
        )

        logging.info(f"Response Status: {resp.status_code}")
        logging.info(f"Response Body: {resp.text}")

        resp.raise_for_status()

        logging.info("========== SUCCESS Kirim_Ke_Odoo ==========")

        # =========================================================
        # 4️⃣ RETURN KE SPIFF (FORMAT RESMI)
        # =========================================================
        return {
            "response": resp.json(),
            "mimetype": "application/json"
        }
