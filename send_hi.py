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
  if not SESSION_STR or not TARGET_USER:
    print("❌ خطأ: TG_SESSION أو TARGET_USER فارغ.", flush=True)
    return

  print(f"1. طول السيشن: {len(SESSION_STR)} حرف", flush=True)
  client = TelegramClient(
      StringSession(SESSION_STR),
      API_ID,
      API_HASH,
      connection_retries=1,
      timeout=10,
  )

  try:
    print("2. جاري الاتصال بتيليجرام...", flush=True)
    await asyncio.wait_for(client.connect(), timeout=15)

    print("3. جاري التحقق من صلاحية السيشن...", flush=True)
    if not await asyncio.wait_for(client.is_user_authorized(), timeout=10):
      print("❌ السيشن منتهي الصلاحية أو محظور/ملغى.", flush=True)
      return

    me = await client.get_me()
    print(f"4. تم الدخول إلى: @{me.username or me.id}", flush=True)

    target = int(TARGET_USER) if TARGET_USER.lstrip("-").isdigit() else TARGET_USER
    await client.send_message(target, MESSAGE_TEXT)
    print(f"✅ تم إرسال '{MESSAGE_TEXT}' إلى {TARGET_USER}", flush=True)

  except asyncio.TimeoutError:
    print(
        "❌ انتهى الوقت (Timeout): السيرفر لم يستجب، غالباً السيشن تالف أو غير"
        " صالح.",
        flush=True,
    )
  except Exception as e:
    print(f"❌ حدث خطأ: {type(e).__name__}: {e}", flush=True)
  finally:
    await client.disconnect()


if __name__ == "__main__":
  asyncio.run(main())
