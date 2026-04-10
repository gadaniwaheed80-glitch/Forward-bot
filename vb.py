from telethon import TelegramClient, events
import re
from flask import Flask
from threading import Thread

# --- Aapki Details ---
API_ID = 27966868
API_HASH = '26d2b3f734b9fdbc3b724b23779085ce'
# Bot token ki zaroorat nahi hai user bot mein
SOURCE_CH_ID = -1003481572799
DEST_CH_ID = -1002625279394
NEW_USERNAME = '@Forex_Masters9'
# --------------------

app = Flask('')
@app.route('/')
def home():
    return "Bot is Running!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# Yahan hum client ko aapke account se connect kar rahe hain
client = TelegramClient('user_session', API_ID, API_HASH)
msg_mapping = {}

@client.on(events.NewMessage(chats=SOURCE_CH_ID))
async def handler(event):
    message_text = event.message.message
    if message_text:
        message_text = re.sub(r'@\w+', NEW_USERNAME, message_text)
    
    reply_to_id = None
    if event.message.reply_to:
        old_reply_id = event.message.reply_to.reply_to_msg_id
        reply_to_id = msg_mapping.get(old_reply_id)

    try:
        # Aapka account destination channel mein admin hona chahiye
        sent_msg = await client.send_message(
            DEST_CH_ID, 
            message_text or '', 
            file=event.message.media, 
            reply_to=reply_to_id
        )
        msg_mapping[event.message.id] = sent_msg.id
        print("Message forwarded successfully!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    keep_alive()
    print("Bot start ho raha hai... Console check karein OTP ke liye.")
    client.start() # Yeh aapse phone number aur OTP maangega
    client.run_until_disconnected()
