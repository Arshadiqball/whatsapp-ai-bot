# WhatsApp AI Bot

A WhatsApp AI bot with one session per phone number. Text is answered. Audio must arrive as a transcript.

People look this up as `whatsapp ai bot github` when they want source code they can run, read, and change.

## Features

- Sessions are keyed by phone number.
- A message is stored before the reply.
- Audio without a transcript is rejected.
- The reply cites the session length.

## Quick start

```bash
python whatsapp_ai_bot.py
python test_whatsapp_ai_bot.py
```

## Example

```python
from whatsapp_ai_bot import Inbox
print(Inbox().on_message("+15551212", "Hello")["reply"])
```

## How it fits together

on_message() is what your WhatsApp webhook calls after it has verified the sender.

## Limits

Connecting a provider is your step. This file is the session and the reply rule.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
