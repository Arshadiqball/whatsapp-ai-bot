"""WhatsApp sessions keyed by phone number."""
from __future__ import annotations

class Inbox:
    def __init__(self) -> None:
        self.sessions: dict[str, list[str]] = {}
    def on_message(self, phone: str, text: str, kind: str = "text") -> dict:
        number = phone.strip()
        body = text.strip()
        if not number.startswith("+") or len(number) < 8:
            raise ValueError("phone number required")
        if kind not in {"text", "audio"} or not body:
            raise ValueError("text or audio transcript required")
        self.sessions.setdefault(number, []).append(body)
        return {"reply": f"{body} ({len(self.sessions[number])} in this chat)", "phone": number}

def main() -> None:
    print(Inbox().on_message("+15551212", "Hello")["reply"])

if __name__ == "__main__":
    main()
