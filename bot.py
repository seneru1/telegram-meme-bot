import os
import random

import telebot
from dotenv import load_dotenv
from telebot import types


load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")

if ADMIN_CHAT_ID == "your_chat_id_here":
    ADMIN_CHAT_ID = None

if not TOKEN or TOKEN == "your_token_here":
    print("BOT_TOKEN не найден. Проверь файл .env")
    exit()

bot = telebot.TeleBot(TOKEN)

CALL_ANTON_BUTTON = "Позвать Антона"
COMPUTER_BUTTON = "Он опять в компе?"
COMPLIMENT_BUTTON = "Сказать милоту"
EXCUSE_BUTTON = "Выдать оправдание"
WHERE_ANTON_BUTTON = "Где Антон?"
HUG_BUTTON = "Хочу обнимашку"
TODAY_BUTTON = "Что сегодня?"
DONT_BE_DUMB_BUTTON = "Антон, не тупи"
URGENT_TO_YULIA_BUTTON = "Срочно к Юле"

CALL_ANTON_REPLIES = [
    "anton summoned",
    "ща пну его морально",
    "бля опять. зову",
    "who tf called me",
    "Юля нажала кнопку тревоги",
    "зовут работягу...",
    "accepted.",
    "ладно иду",
    "ща вылезаю из под кровати",
    "Антон, spawn сюда",
    "вызов принят, ща будет суета",
    "он услышал. сделал вид что не услышал. но услышал",
]

COMPUTER_REPLIES = [
    "он в компе, но клянётся что это ради будущего",
    "сказал 'пять минут' 47 минут назад",
    "в компе. классика жанра",
    "bro застрял в мониторе",
    "да. опять alt-tab жизни",
    "он открыл ноут и исчез как батя за хлебом",
    "он занят. чем? да ничем",
    "в компе. skill issue",
    "сидит и делает лицо занятого",
    "Антон detected: за компом",
]

COMPLIMENTS = [
    "Юля queen detected",
    "у Юли сегодня +100 к красоте",
    "Юля, ты солнышко, без обсуждений",
    "Антону пиздец как повезло",
    "Юля, ты главная причина вылезти из компа",
    "Юля detected. Антон required.",
]

EXCUSES = [
    "я был занят очень важным нихуя",    "мозг сказал brb",
    "я не тупил, я думал медленно",
    "я хотел как лучше, получилось как Антон",
    "был занят. доказательств нет",
    "пиздец, опять время само прошло",
]

WHERE_ANTON_REPLIES = [
    "где-то рядом, делает вид что занят",
    "на месте. просто завис",
    "в компе. душой тоже в компе. пиздец",
    "ищем работягу...",
    "Антон lost connection",
    "скорее всего сидит и моргает",
    "где Антон? хороший вопрос",
    "он в режиме 'ща'",
    "лежит как важный документ",
    "в зоне доступа, но это неточно",
    "проверяю под кроватью",
]

HUG_REPLIES = [
    "Юля запросила обнимашку. Приоритет: максимальный",
    "Антон, обнять Юлю. быстро",
    "ща отправлю Антона руками",
    "Антон, прекращай быть мебелью",
    "обнимашка должна быть доставлена лично",
    "ладно, это важнее компа",
    "если Антон рядом, пусть идёт обнимать",
    "запрос принят. обнимашка в очереди номер один",
    "Антон, вставай. там Юля",
]

TODAY_REPLIES = [
    "сегодня план: меньше тупить, больше обнимать Юлю",
    "сегодня Антону надо быть нормальным. сложно, но можно",    "сегодня без героизма. просто иди к Юле",
    "сегодня vibe: чай, Юля, не лагать",
    "сегодня Антон исправляется. maybe",
    "сегодня комп подождёт. Юля нет",
    "сегодня надо не проебать момент",
    "сегодня: Юля главная, Антон старается",
    "сегодня будет норм, если Антон не уйдёт в AFK",
    "сегодня работаем по плану: любить Юлю и воркать",
]

DONT_BE_DUMB_REPLIES = [
    "Антон, не тупи. буквально",
    "bro, соберись",
    "Антон, включи голову. хотя бы демку",
    "не тупи mode: on",
    "Антон, хватит быть NPC",
    "просыпайся, тебя любят",
    "камон, работяга",
    "сейчас бы не тупить",
    "Антон, не позорь бота",
    "бля, ну соберись",
    "у тебя одна задача: быть норм рядом с Юлей",
]

URGENT_TO_YULIA_REPLIES = [
    "срочный вызов принят",
    "Антон, к Юле. бегом",
    "Юля нажала красную кнопку",
    "пиздец, тревога",
    "anton emergency summon",
    "зовут работягу, без разговоров",
    "Антон, вылезай из компа, тебя ждёт жена",
    "accepted. бегу",
    "Юля requested. Антон required.",
    "это уже не учебная тревога",
    "всё бросай и иди",
]

FALLBACK_REPLIES = [
    "я не понял, но звучит важно",
    "bro что",
    "можно кнопкой? я туповат",
    "я бот простой. жми, я делаю",
    "не вывез запрос, сорян",
    "так, это уже сложно",
    "я бы ответил умно, но не сегодня",
    "accepted, но непонятно что accepted",
    "пиши Антону, я тут декоративный",
    "я завис на этом сообщении",
    "Юля права, даже если я не понял",
]


def make_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton(CALL_ANTON_BUTTON))
    markup.add(
        types.KeyboardButton(URGENT_TO_YULIA_BUTTON),
        types.KeyboardButton(DONT_BE_DUMB_BUTTON),
    )
    markup.add(
        types.KeyboardButton(COMPUTER_BUTTON),
        types.KeyboardButton(COMPLIMENT_BUTTON),
    )
    markup.add(
        types.KeyboardButton(EXCUSE_BUTTON),
        types.KeyboardButton(WHERE_ANTON_BUTTON),
    )
    markup.add(
        types.KeyboardButton(HUG_BUTTON),
        types.KeyboardButton(TODAY_BUTTON),
    )
    return markup


def notify_admin(text):
    if not ADMIN_CHAT_ID:
        return

    try:
        bot.send_message(ADMIN_CHAT_ID, text)
    except Exception as error:
        print(f"Не удалось отправить уведомление Антону: {error}")


def send_random(chat_id, replies):
    bot.send_message(chat_id, random.choice(replies))


@bot.message_handler(commands=["start", "menu"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Юля, привет. Это бот-паникёр Антона. Жми кнопки, будем его доставать.",
        reply_markup=make_menu(),
    )


@bot.message_handler(commands=["help"])
def help_command(message):
    bot.send_message(
        message.chat.id,
        "Команды:\n"
        "/start - меню\n"
        "/menu - кнопки ещё раз\n"
        "/myid - узнать chat_id\n\n"
        "Если жать тревожные кнопки, Антону реально прилетит сообщение.",
        reply_markup=make_menu(),
    )


@bot.message_handler(commands=["myid"])
def myid(message):
    bot.send_message(message.chat.id, f"Твой chat_id: {message.chat.id}")


@bot.message_handler(func=lambda message: True)
def buttons(message):
    text = message.text or ""

    if text == CALL_ANTON_BUTTON:
        send_random(message.chat.id, CALL_ANTON_REPLIES)
        notify_admin(" Юля нажала тревожную кнопку. Антон, иди к ней.")

    elif text == URGENT_TO_YULIA_BUTTON:
        send_random(message.chat.id, URGENT_TO_YULIA_REPLIES)
        notify_admin("🚨 срочно к Юле. это не учебка. вылезай.")

    elif text == DONT_BE_DUMB_BUTTON:
        send_random(message.chat.id, DONT_BE_DUMB_REPLIES)

    elif text == COMPUTER_BUTTON:
        send_random(message.chat.id, COMPUTER_REPLIES)

    elif text == COMPLIMENT_BUTTON:
        send_random(message.chat.id, COMPLIMENTS)

    elif text == EXCUSE_BUTTON:
        send_random(message.chat.id, EXCUSES)

    elif text == WHERE_ANTON_BUTTON:
        send_random(message.chat.id, WHERE_ANTON_REPLIES)

    elif text == HUG_BUTTON:
        send_random(message.chat.id, HUG_REPLIES)
        notify_admin("Юля запросила обнимашку. Антон, это приоритет. вставай.")

    elif text == TODAY_BUTTON:
        send_random(message.chat.id, TODAY_REPLIES)

    else:
        send_random(message.chat.id, FALLBACK_REPLIES)


print("BOT RUNNING...")
bot.infinity_polling(none_stop=True)
