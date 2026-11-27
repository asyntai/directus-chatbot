"""A small stand-in for the Asyntai chat API, used by test_extension.py.

POST /api/v1/chat/  answers like the real API.
GET  /_calls        lists the requests it received.
GET  /_reset        clears that list.

Run:  python tests/stub_api.py   (listens on port 9000)
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CALLS = []
HISTORY = {}

ANSWERS = {
    "vacation": "Full-time staff get 25 days of paid leave a year, plus public holidays. Request leave in Personio at least two weeks ahead.",
    "expenses": "Submit expenses in Payhawk within 30 days of the purchase. Anything above 200 EUR needs your team lead to approve it first.",
    "brand": "The brand templates are in the shared Marketing folder.",
}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send(self, status, data):
        raw = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/_calls":
            return self.send(200, CALLS)
        if self.path == "/_reset":
            CALLS.clear()
            HISTORY.clear()
            return self.send(200, {"ok": True})
        return self.send(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/v1/chat/":
            return self.send(404, {"error": "not found"})
        length = int(self.headers.get("Content-Length") or 0)
        body = json.loads(self.rfile.read(length) or b"{}")
        auth = self.headers.get("Authorization", "")
        CALLS.append({"auth": auth, "agent": self.headers.get("User-Agent", ""), "body": body})

        if auth != "Bearer test-key-12345":
            return self.send(401, {"success": False, "error": "Invalid API key"})

        message = body.get("message", "")
        session = body.get("session_id", "")
        if "make it fail" in message:
            return self.send(200, {"success": False, "error": "Monthly message limit reached"})

        answer = next((a for k, a in ANSWERS.items() if k in message.lower()), None)
        if answer is None:
            previous = HISTORY.get(session)
            answer = ("Following on from your question about %s: about two days." % previous) if previous else "No answer."
        HISTORY[session] = message
        return self.send(200, {"success": True, "response": answer, "session_id": session})


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 9000), Handler).serve_forever()
