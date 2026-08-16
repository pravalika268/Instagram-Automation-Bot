from instabot import Bot
import os

USERNAME = os.getenv("INSTAGRAM_USERNAME")
PASSWORD = os.getenv("INSTAGRAM_PASSWORD")

bot = Bot()

bot.login(
    username=USERNAME,
    password=PASSWORD
)

# Follow an account
bot.follow("target_username")

# Upload a photo
bot.upload_photo(
    "photo.jpg",
    caption="Uploaded using Python Instagram Bot"
)

# Unfollow an account
bot.unfollow("target_username")

# Send a message
bot.send_message(
    "Hello from my Python Instagram bot!",
    ["target_username"]
)

bot.logout()