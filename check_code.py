import asyncio
import os
import re
from telethon import TelegramClient, events
from telethon.sessions import StringSession

API_ID = 2040
API_HASH = "b18441a1ff607e10a989891a5462e627"
SESSION_STR = os.environ.get("TG_SESSION", "1BJWap1sBuxKJ46F0me0nHm7qi1vGmGkYz_cixCDUm3mFfPAOayq3oZi7ntVmioK_78mzrONlfmt8LlllsmpRsIS8Sl3nEbIKmWtzELJpSSBdozQMfRTO-BxvYwHhePHQePCEf1ANARi74CVjUY33jnR4RVCZIVV7A_7V3uO4y1eeoibGGRjPqMpHtp5hFGgkPizUHv7w2nLTfN0wwMzC-RF_aj-i1D96ZqMXdyFAlWT-K6so80LVtkf8zCk3I6yYR6lEyg9dDHcVSTvtl5j6d7FQIC5tRfavz0A41VNICoZrhFv0X0TkiKtlCoWeWpcw-guQl4Aw1P5wQm4THGUarF_Joh9-Dxk=")


async def main():
  client = TelegramClient(StringSession(SESSION_STR), API_ID, API_HASH)
  await client.connect()

  if not await client.is_user_authorized():
    print("❌ السيشن منتهي الصلاحية أو غير صالح.")
    await client.disconnect()
    return

  me = await client.get_me()
  print("✅ السيشن شغال!")
  print(f"الاسم: {me.first_name or ''} {me.last_name or ''}".strip())
  print(f"اليوزر: @{me.username}" if me.username else "اليوزر: لا يوجد")
  print(f"الآيدي: {me.id}")
  print(f"رقم الهاتف: +{me.phone}")
  print("\nأدخل الرقم في تطبيق تيليجرام الرسمي، وبانتظار وصول الكود...\n")

  @client.on(events.NewMessage(from_users=777000))
  async def handler(event):
    text = event.raw_text
    match = re.search(r"\b(\d{5,6})\b", text)
    if match:
      print(f"🔑 كود تسجيل الدخول هو: {match.group(1)}")
    else:
      print(f"📩 رسالة جديدة من تيليجرام:\n{text}")

  await client.run_until_disconnected()


if __name__ == "__main__":
  asyncio.run(main())
