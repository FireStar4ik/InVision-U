import os
import telebot
from dotenv import load_dotenv

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from backend.services.ai_service import evaluate_candidate_with_llm
from backend.models.schema import CandidateRawData
from backend.services.scorer import run_openai_evaluation

load_dotenv()

# We need a new token from BotFather. User should put it in .env
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not BOT_TOKEN:
    print("Please set TELEGRAM_BOT_TOKEN in backend/.env")
    exit(1)

bot = telebot.TeleBot(BOT_TOKEN)

# In-memory session store (In real app, use Redis/DB)
user_sessions = {}

QUESTIONS = [
    "Отлично! Расскажи кратко о своих главных академических или внеучебных достижениях? (Олимпиады, секции)",
    "Почему именно inVision U? Какая у тебя главная цель на эту программу?",
    "Расскажи о ситуации, где ты сам начал инициативу (создал проект, клуб, повел людей за собой). Что было сложным и как ты справился?"
]

@bot.message_handler(commands=['start'])
def start_interview(message):
    chat_id = message.chat.id
    user_sessions[chat_id] = {
        "step": 0,
        "name": message.from_user.first_name,
        "achievements": "",
        "motivation": "",
        "leadership": ""
    }
    bot.send_message(
        chat_id, 
        "Привет! Я AI-ассистент приёмной комиссии inVision U. 🎓\n\nЯ проведу для тебя первичное интервью, чтобы лучше понять твой путь, мотивацию и лидерский потенциал.\nДавай начнем!\n\n" + QUESTIONS[0]
    )

@bot.message_handler(func=lambda message: message.chat.id in user_sessions)
def handle_answers(message):
    chat_id = message.chat.id
    session = user_sessions[chat_id]
    step = session["step"]

    # Save answers
    if step == 0:
        session["achievements"] = message.text
    elif step == 1:
        session["motivation"] = message.text
    elif step == 2:
        session["leadership"] = message.text

    session["step"] += 1

    if session["step"] < len(QUESTIONS):
        bot.send_message(chat_id, QUESTIONS[session["step"]])
    else:
        bot.send_message(chat_id, "Спасибо за ответы! Я анализирую твой профиль с помощью AI... ⏳")
        
        # Compile raw data
        raw_data = CandidateRawData(
            achievements_count=2, # estimated
            extracurricular_count=2, # estimated
            written_essay=session["motivation"],
            interview_transcript=f"Interview info: {session['achievements']} | {session['leadership']}"
        )
        
        try:
            # Generate evaluation using our existing pipeline
            eval_result = evaluate_candidate_with_llm(raw_data)
            
            # Formulate a report for the recruiter (we just send it to the chat for demo)
            score = eval_result.get("hybrid_score", {})
            evidence = eval_result.get("evidence", [])
            recommendation = eval_result.get("shortlist_recommendation", "Unknown")
            
            report = f"✅ **Анализ завершен!** (Это видит комиссия)\n\n"
            report += f"**Рекомендация:** {recommendation}\n"
            report += f"**Лидерство:** {score.get('leadership', 0)}/10\n"
            report += f"**Рост/Потенциал:** {score.get('growth', 0)}/10\n"
            report += f"**Аутентичность:** {score.get('authenticity', 0)}/10\n\n"
            
            if evidence:
                report += f"🔍 **AI Заметил:** {evidence[0].get('reasoning')}"
                
            bot.send_message(chat_id, report, parse_mode="Markdown")
        except Exception as e:
            bot.send_message(chat_id, f"Произошла ошибка при анализе: {str(e)}")
            
        del user_sessions[chat_id] # Clear session

if __name__ == "__main__":
    print("Bot is polling...")
    bot.polling(none_stop=True)
