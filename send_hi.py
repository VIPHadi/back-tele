import asyncio
import os
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = int(os.environ.get("TG_API_ID", "2040"))
API_HASH = os.environ.get("TG_API_HASH", "b18441a1ff607e10a989891a5462e627")
SESSION_STR = os.environ["TG_SESSION"]  # سيشن الحساب الثاني @WwWwWwZ
TARGET_USER = os.environ[
    "TARGET_USER"
]  # آيدي أو يوزر حسابك الأساسي الذي ستصله الرسالة
MESSAGE_TEXT = os.environ.get("MESSAGE_TEXT", "مرحبا ايشي")


async def main():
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
