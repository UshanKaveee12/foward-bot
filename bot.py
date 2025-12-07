import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, filters, ContextTypes

# ඔයා එවපු Token එක මෙතනට දැම්මා
BOT_TOKEN = "8593464574:AAF02DE8Fp1xfMtShWAfJLcCmWfUlKF5n_I"

# Logging සකස් කිරීම (දෝෂ බලාගැනීම සඳහා)
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """බොට්ව Start කළ විට පෙන්වන පණිවිඩය"""
    await update.message.reply_text(
        "👋 **Forward Cover Bot** වෙත සාදරයෙන් පිළිගනිමු!\n\n"
        "ඔයාට මැසේජ් යවන්න ඕනි තැන තෝරගන්න:\n\n"
        "1️⃣ **Channel එකකට යවන්න:**\n"
        "`/set @channelusername` (බොට්ව Channel එකේ Admin කරන්න අමතක කරන්න එපා)\n\n"
        "2️⃣ **Saved Messages (ඔයාටම) යවාගන්න:**\n"
        "`/set me`"
    )

async def set_destination(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Channel එක හෝ Saved Messages තෝරාගැනීම"""
    
    if not context.args:
        await update.message.reply_text("⚠️ වැරදියි! පහත විදිහට පාවිච්චි කරන්න:\n\nChannel එකට: `/set @channelname`\nඔයාටම එවාගන්න: `/set me`")
        return

    input_arg = context.args[0]

    # User '/set me' කියලා ගැහුවොත්
    if input_arg.lower() == "me":
        # User ගේ ID එක Target එක විදිහට සෙට් වෙනවා
        context.user_data['target_chat'] = update.effective_user.id
        await update.message.reply_text("✅ **Saved Messages වෙත සකසන ලදී!**\nදැන් ඔයා එවන ඕනෑම දෙයක් ආයෙමත් ඔයාටම (Forward Tag එක නැතුව) එවනු ලැබේ.")
    
    # User Channel එකක් දුන්නොත්
    else:
        context.user_data['target_chat'] = input_arg
        await update.message.reply_text(f"✅ **Channel එක සකසන ලදී: {input_arg}**\nදැන් මැසේජ් යන්නේ මේ Channel එකට.\n(බොට්ව Admin දාන්න අමතක කරන්න එපා!)")

async def forward_cover(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """මැසේජ් එක Copy කරන කොටස"""
    target_chat = context.user_data.get('target_chat')

    # තාම තැනක් set කරලා නැත්නම් මතක් කිරීමක්
    if not target_chat:
        await update.message.reply_text("⚠️ තාම යවන්න ඕනි කොහාටද කියලා තීරණය කරලා නෑ.\n`/set me` හෝ `/set @channelname` ගහන්න.")
        return

    if update.message:
        try:
            # තෝරාගත් තැනට (Channel or User) මැසේජ් එක Copy කිරීම
            # copy_message මගින් Forward tag එක ඉවත් වේ
            await update.message.copy(chat_id=target_chat)
            
            # Channel එකකට යැව්වා නම් විතරක් 'Sent' කියලා කියන්න
            if target_chat != update.effective_user.id:
                await update.message.reply_text("✅ Sent!")
            
        except Exception as e:
            await update.message.reply_text(f"❌ Error: {e}\n\n(බොට්ව Channel එකේ Admin කරලා නැත්නම් හෝ Username එක වැරදි නම් මෙය සිදුවිය හැක).")

def main():
    print("Bot is starting...")
    # Application එක හදමු
    app = Application.builder().token(BOT_TOKEN).build()

    # Commands ඇඩ් කිරීම
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("set", set_destination))

    # Messages හැසිරවීම (Commands හැර අනෙක් සියල්ල)
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, forward_cover))

    print("Bot is running successfully!")
    app.run_polling()

if __name__ == "__main__":
    main()