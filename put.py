from http.server import BaseHTTPRequestHandler, HTTPServer
import json

data = [
    {"id": 1, "name": "Haven Okunole", "role": "Designer"},
    {"id": 2, "name": "Ayo Haven", "role": "Developer"}
]
id_data = 3  # next available ID


class BasicAPI(BaseHTTPRequestHandler):
    def send_data(self, payload, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode())

    def do_PUT(self):
        global data
        content_size = int(self.headers.get("Content-Length", 0))
        raw_data = self.rfile.read(content_size).decode("utf-8")

        if not raw_data:
            self.send_data({"error": "Empty request body"}, status=400)
            return

        try:
            put_data = json.loads(raw_data)
            record_id = put_data.get("id")

            if not record_id:
                self.send_data(
                    {"error": "ID is required to update data"}, status=400)
                return

            for record in data:
                if record["id"] == record_id:
                    record.update(put_data)
                    self.send_data({
                        "message": "Data edited successfully!",
                        "data": record
                    }, status=200)
                    return

            self.send_data({"error": "Record not found"}, status=404)

        except json.JSONDecodeError:
            self.send_data({"error": "Invalid JSON format"}, status=400)


def run():
    print("Application is running on http://localhost:5000")
    HTTPServer(('localhost', 5000), BasicAPI).serve_forever()


run()
