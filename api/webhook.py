import json
import os
import urllib.request
import urllib.parse


TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 2064892895


def telegram(method, data):
    url = f"https://api.telegram.org/bot{TOKEN}/{method}"
    encoded = urllib.parse.urlencode(data).encode()

    request = urllib.request.Request(url, data=encoded)
    urllib.request.urlopen(request)


def handler(request):
    try:
        update = json.loads(request.body)

        message = update.get("message")

        if not message:
            return {
                "statusCode": 200,
                "body": "OK"
            }

        chat_id = message["chat"]["id"]
        text = message.get("text", "")

        # /start
        if text.startswith("/start"):
            telegram(
                "sendMessage",
                {
                    "chat_id": chat_id,
                    "text": (
                        "👋 Привет!\n\n"
                        "Добро пожаловать в наш чат! 💬\n\n"
                        "Если хочешь пожаловаться на пользователя, "
                        "используй:\n\n"
                        "/warn причина жалобы"
                    )
                }
            )

        # /warn
        elif text.startswith("/warn"):
            complaint = text[5:].strip()

            if not complaint:
                telegram(
                    "sendMessage",
                    {
                        "chat_id": chat_id,
                        "text": (
                            "⚠️ Напиши причину жалобы после /warn.\n\n"
                            "Например:\n"
                            "/warn пользователь оскорбляет меня"
                        )
                    }
                )

            else:
                user = message.get("from", {})

                name = user.get("first_name", "Неизвестный")
                username = user.get("username", "нет")
                user_id = user.get("id", "неизвестен")

                telegram(
                    "sendMessage",
                    {
                        "chat_id": ADMIN_ID,
                        "text": (
                            "🚨 НОВАЯ ЖАЛОБА\n\n"
                            f"👤 Пользователь: {name}\n"
                            f"🔗 Username: @{username}\n"
                            f"🆔 ID: {user_id}\n\n"
                            f"📝 Жалоба:\n{complaint}"
                        )
                    }
                )

                telegram(
                    "sendMessage",
                    {
                        "chat_id": chat_id,
                        "text": "✅ Жалоба отправлена администратору."
                    }
                )

        return {
            "statusCode": 200,
            "body": "OK"
        }

    except Exception as e:
        print("ERROR:", e)

        return {
            "statusCode": 200,
            "body": "OK"
                }
