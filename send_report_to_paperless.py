import requests

class Send_Report_To_Paperless:
    """
    Spiff Connector - Simpan APD Report ke Paperless
    """
    def execute(self, operator_input, task_data):

        # -------------------------------------------------
        # AMBIL HASIL DARI TASK SEBELUMNYA (Generate PDF)
        # -------------------------------------------------
        report_result = task_data.get("spiff__Activity_1lrbd4u_result", {})
        report_data   = report_result.get("data", {})

        pdf_path      = report_data.get("pdf_path")
        pdf_file      = report_data.get("pdf_file")

        if not pdf_path:
            raise Exception("pdf_path tidak ditemukan dari task sebelumnya")

        # -------------------------------------------------
        # PAYLOAD KE SERVICE PAPERLESS
        # -------------------------------------------------
        payload = {
            "spiff__task_data": {
                "pdf_path": pdf_path,
                "title": f"Laporan APD - {pdf_file}"
            }
        }

        # -------------------------------------------------
        # REQUEST KE SERVICE
        # -------------------------------------------------
        response = requests.post(
            "http://spiff_service_paperless:5000/v1/do/upload_to_paperless",
            json=payload,
            timeout=60
        )

        response.raise_for_status()
        result = response.json()

        # -------------------------------------------------
        # SIMPAN KE TASK DATA (UNTUK TASK SELANJUTNYA / LOG)
        # -------------------------------------------------
        task_data["paperless_result"] = result

        return {
            "status": 200,
            "response": result,
            "result": result,
            "mimetype": "application/json"
        }