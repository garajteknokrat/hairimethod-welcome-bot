"""
Bot Auto-Welcome untuk Group Support #hairimethod
=================================================
Bot ini akan menghantar mesej selamat datang secara automatik setiap kali
ada ahli baharu menyertai group Telegram.

CARA GUNA:
1. Pasang library:  pip install python-telegram-bot --upgrade
2. Isikan BOT_TOKEN di bawah (dapat dari @BotFather)
3. Jalankan:  python welcome_bot.py
4. Pastikan bot telah ditambah ke dalam group sebagai ADMIN
   (perlu permission untuk baca mesej & hantar mesej)
"""

import logging
import os
from telegram import Update
from telegram.ext import (
    Application,
    ChatMemberHandler,
    ContextTypes,
)

# ------------------------------------------------------------------
# KONFIGURASI
# ------------------------------------------------------------------
# Token dibaca dari Environment Variable "BOT_TOKEN" (bukan ditulis
# terus dalam kod) — ini penting untuk keselamatan bila kod di-push
# ke GitHub atau di-deploy ke platform hosting seperti Railway.
#
# Untuk testing di komputer sendiri, boleh set env variable dahulu:
#   Windows (Command Prompt):  set BOT_TOKEN=token_anda_di_sini
#   Windows (PowerShell):      $env:BOT_TOKEN="token_anda_di_sini"
#   Mac/Linux:                 export BOT_TOKEN=token_anda_di_sini
#
# Di Railway/Render, token akan diset melalui menu "Variables" di
# dashboard mereka — TIDAK perlu tulis dalam kod ini.
BOT_TOKEN = os.environ.get("BOT_TOKEN")

if not BOT_TOKEN:
    raise SystemExit(
        "ERALAT: BOT_TOKEN tidak dijumpai. Sila set environment variable "
        "BOT_TOKEN sebelum menjalankan bot ini."
    )

WELCOME_MESSAGE = """\
Selamat datang ke Group Support Panduan AI #hairimethod! 🎉

Salam {name}, terima kasih kerana menyertai group ini! Group ini disediakan \
khas untuk pelanggan #hairimethod — tempat anda boleh bertanya soalan, \
berkongsi kemajuan, mendapatkan bantuan teknikal, dan berhubung dengan ahli \
lain yang sama-sama sedang belajar.

📋 Langkah pertama — WAJIB dilakukan dahulu:

📩 Sila semak emel anda — semua pautan video tutorial telah dihantar sejurus \
selepas pembayaran berjaya. Sila tonton SEMUA video mengikut turutan sebelum \
memulakan praktik.

📂 Tidak jumpa emel tersebut? Sila semak folder Spam / Junk / Promotions \
dahulu — selalunya tersembunyi di situ.

⏳ Sekiranya telah menyemak semua tempat dan masih tidak jumpa selepas 15 \
minit, sila balas di sini dengan nama penuh + no. telefon yang digunakan \
semasa pembelian, saya akan kesan dan hantar semula.

📖 Peraturan Group (ringkas):
1️⃣ Kekalkan perbualan berkaitan #hairimethod sahaja
2️⃣ Hormati ahli lain, semua tahap dialu-alukan
3️⃣ Gunakan nama sebenar/nama yang dikenali
4️⃣ Soalan teknikal → sertakan tangkapan skrin/rakaman skrin

⏱️ Waktu respon: dalam masa 24 jam (biasanya lebih pantas).

Jangan segan untuk bertanya, semua orang bermula dari sifar. Mari kita \
berkembang bersama! 💪
"""

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def welcome_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Dipanggil setiap kali status ahli dalam chat berubah (join, leave, dll)."""
    result = update.chat_member
    if result is None:
        return

    old_status = result.old_chat_member.status
    new_status = result.new_chat_member.status

    # Hanya trigger bila status berubah dari "bukan ahli" -> "ahli"
    joined_statuses = {"member", "restricted"}
    left_statuses = {"left", "kicked", "banned"}

    if old_status in left_statuses and new_status in joined_statuses:
        user = result.new_chat_member.user
        name = user.first_name or user.username or "ahli baharu"

        await context.bot.send_message(
            chat_id=result.chat.id,
            text=WELCOME_MESSAGE.format(name=name),
        )
        logger.info(f"Mesej selamat datang dihantar untuk: {name}")


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Handler ini "mendengar" perubahan status ahli (join/leave)
    app.add_handler(
        ChatMemberHandler(welcome_new_member, ChatMemberHandler.CHAT_MEMBER)
    )

    logger.info("Bot sedang berjalan... Tekan Ctrl+C untuk henti.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
