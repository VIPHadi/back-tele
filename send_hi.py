import asyncio
import os
from telethon import TelegramClient
from telethon.sessions import StringSession

raw_api_id = os.environ.get("TG_API_ID", "").strip()
API_ID = int(raw_api_id) if raw_api_id else 2040
API_HASH = (
    os.environ.get("TG_API_HASH", "").strip()
    or "b18441a1ff607e10a989891a5462e627"
)
SESSION_STR = os.environ.get("TG_SESSION", "").strip()
TARGET_USER = os.environ.get("TARGET_USER", "").strip()
MESSAGE_TEXT = os.environ.get("MESSAGE_TEXT", "").strip() or "مرحبا ايشي"


async def main():
  if not SESSION_STR:
    print("❌ خطأ: متغير TG_SESSION فارغ أو غير موجود.")
    return

  if not TARGET_USER:
    print("❌ خطأ: متغير TARGET_USER فارغ أو غير موجود.")
    return

  async with TelegramClient(
      StringSession(SESSION_STR), API_ID, API_HASH
  ) as client:
    me = await client.get_me()
    print(f"متصل بالحساب: @{me.username or me.id}")

    target = int(TARGET_USER) if TARGET_USER.lstrip("-").isdigit() else TARGET_USER
    await client.send_message(target, MESSAGE_TEXT)
    print(f"✅ تم إرسال '{MESSAGE_TEXT}' إلى {TARGET_USER}")


if __name__ == "__main__":
  asyncio.run(main())
