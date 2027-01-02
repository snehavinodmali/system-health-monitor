
import requests
import time


class WebsiteCheck:

    def __init__(self, url):
        self.url = url

    def check_website(self):

        start_time = time.time()

        try:
            response = requests.get(
                self.url,
                timeout=5
            )

            end_time = time.time()

            response_time = (end_time - start_time) * 1000

            if response.status_code >= 200 and response.status_code < 300:
                status = "OK"

            elif response.status_code >= 400:
                status = "FAIL"

            else:
                status = "WARN"

            return {
                "url": self.url,
                "status_code": response.status_code,
                "response_ms": round(response_time, 2),
                "status": status,
                "detail": "Website checked successfully"
            }

        except requests.exceptions.Timeout:
            return {
                "url": self.url,
                "status_code": 0,
                "response_ms": 0,
                "status": "FAIL",
                "detail": "Request timed out"
            }

        except requests.exceptions.ConnectionError:
            return {
                "url": self.url,
                "status_code": 0,
                "response_ms": 0,
                "status": "FAIL",
                "detail": "Connection failed"
            }

        except requests.exceptions.RequestException as e:
            return {
                "url": self.url,
                "status_code": 0,
                "response_ms": 0,
                "status": "FAIL",
                "detail": str(e)
            }
