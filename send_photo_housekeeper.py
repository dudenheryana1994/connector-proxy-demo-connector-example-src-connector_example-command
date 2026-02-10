import requests

class Kirim_Photo_Housekeeper:
    """
    Spiff Connector - Kirim Photo Housekeeper
    """

    def execute(self, context, args=None):
        if not args:
            raise Exception("args is required")

        # -------------------------------------------------
        # AMBIL DATA DARI SERVICE TASK
        # -------------------------------------------------
        hash_value = args.get("hash")

        if not hash_value:
            raise Exception("hash is required")

        # -------------------------------------------------
        # KIRIM KE SERVICE PHOTO
        # -------------------------------------------------
        resp = requests.post(
            "http://spiff_service_photo:7040/v1/do/memotret_housekeeper",
            json={
                "spiff__task_data": {
                    "hash": hash_value
                }
            },
            timeout=30
        )

        resp.raise_for_status()

        # -------------------------------------------------
        # RETURN RESULT
        # -------------------------------------------------
        return {
            "response": resp.json(),
            "mimetype": "application/json"
        }