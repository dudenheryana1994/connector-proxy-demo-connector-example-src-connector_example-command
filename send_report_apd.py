import requests

class Report_PDF:
    """
    Spiff Connector - Generate APD PDF Report
    """
    def execute(self, operator_input, task_data):

        # -------------------------------------------------
        # DATA DARI WORKFLOW (TASK SEBELUMNYA)
        # -------------------------------------------------
        pakai_sepatu    = task_data.get("pakai_sepatu")
        pakai_apron     = task_data.get("pakai_apron")
        pakai_masker    = task_data.get("pakai_masker")
        tanggal         = task_data.get("tanggal")
        
        variables       = task_data.get("variables", {})
        username        = variables.get("username", "")
        kegiatan        = variables.get("kegiatan", "")

        activity_result = task_data.get("spiff__Activity_1c4i20j_result", {})
        foto_base64     = activity_result.get("photo_base64") or ""

        # -------------------------------------------------
        # PAYLOAD UNTUK REQUEST
        # -------------------------------------------------
        payload = {
            "spiff__task_data": {
                "tanggal": tanggal,
                "pakai_sepatu": bool(pakai_sepatu),
                "pakai_apron": bool(pakai_apron),
                "pakai_masker": bool(pakai_masker),
                "foto_base64": foto_base64,
                "username": username,
                "kegiatan": kegiatan,
            }
        }

        # -------------------------------------------------
        # EKSEKUSI API POST
        # -------------------------------------------------
        response = requests.post(
            "http://spiff_apd_report:8090/v1/do/generate_spiff_apd_report",
            json=payload,
            timeout=60
        )

        response.raise_for_status()
        result = response.json()

        # -------------------------------------------------
        # OUTPUT & RETURN
        # -------------------------------------------------
        task_data["apd_report_pdf"] = result
        pdf_result = result

        return {
            "status": 200,
            "response": pdf_result,
            "result": pdf_result,
            "mimetype": "application/json"
        }