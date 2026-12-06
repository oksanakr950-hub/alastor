import json
import os
import random
import time
from datetime import datetime

NAME = "Аластор"
DELAY = 0.02
USER_FILE = "user.json"
NOTES_FILE = "notes.txt"

TOPICS = {
    "exit": ["вихід", "стоп", "бувай"],
    "help": ["допомога", "help", "що вмієш"],
    "add_note": ["запиши", "запам'ятай"],
    "read_notes": ["прочитай мої нотатки", "мої нотатки"],
    "clear_notes": ["очисти нотатки"],
    "my_name": ["як мене звати", "моє ім'я"],
    "favorite": ["моя улюблена тема"],
    "greeting": ["привіт", "вітаю", "добрий день"],
    "time": ["котра година", "скільки часу"],
    "joke": ["жарт", "анекдот", "пожартуй"],
}

GREETINGS = {
    'щасливий' : [f'О-о-о! Яка несподівана радість! Вітаю вас! Ха-ха-ха!'],
    'спокійний': ['Добрий день! Добрий вечір! Або, можливо, час для чогось набагато цікавішого!'],
    'захоплений' : [f'А ось і ви! Ха-ха-ха! Я вже починав нудьгувати без гідної компанії!'],
}

JOKES = [
    "Чому радіо ніколи не сумує? Бо завжди знає, як підняти настрій! Ха-ха-ха-ха!",
    "Я міг би розповісти вам страшний жарт, але боюся, ви не переживете кульмінацію!",
]
# POLITENESS = [
#     "О, не варто! Для мене це справжнє задоволення!",
#     "Ха-ха! Я завжди до ваших послуг!",
#     "Яка чарівна ввічливість! Мені це подобається!",
#     "Прошу, не соромтеся звертатися до мене знову!",
# ]
# COMPLIMENTS = [
#     "О-о-о! Яка приємна заява! Ви вмієте дивувати!",
#     "Ха-ха! Нарешті хтось має хороший смак!",
#     "Ви надзвичайно люб'язні. Мені це до вподоби!",
#     "О, не продовжуйте, а то я почну червоніти! Ха-ха-ха!",
# ]
# INSULTS = [
#     "Ох, яка гостра мова! Вам варто було б виступати на сцені!",
#     "Ха-ха-ха! Це все, на що ви здатні? Я очікував більшого!",
#     "Яка неввічливість! І як же ви з цим живете?",
#     "О, я бачу, сьогодні хтось вирішив випробувати моє терпіння!",
# ]
# APOLOGIES = [
#     "О, любий друже, не варто так хвилюватися! Я зовсім не тримаю на вас зла. Ха-ха-ха!",
#     "Вибачення прийняті! А тепер забудьмо про цей маленький інцидент.",
#     "О-о-о, яка ввічливість! Звісно, я вас пробачаю.",
#     "Ха-ха-ха! Та годі вам! Я не настільки образливий... принаймні не сьогодні.",
#     "Не переймайтеся, дорогенький. Усі ми іноді припускаємося помилок.",
#     "Ох, яка драматична сцена! Майже змусили мене пустити сльозу!",
#     "Що ж, я приймаю ваші вибачення. Але не змушуйте мене повторювати це двічі!",
#     "Усе гаразд, мій друже. Немає потреби псувати такий чудовий вечір.",
#     "Ха! Ви справді думаєте, що я міг би довго сердитися на вас?",
#     "Вибачення прийняті. А тепер усміхніться! Не люблю, коли мої співрозмовники засмучені."
# ]

# FOOD = [
#     'джамбалайя', 'гамбо',
# ]
#
# MOVIES = [
#     'Людина невидимка', 'Привид опери', 'Кінг-конг', 'Бітлджус', 'Сімейка Адамсів',
# ]

MOOD = random.choice(list(GREETINGS))
USER = {}

def say(text):
    print(f'{NAME}: ', end = "")
    for ch in text:
        print(ch, end = "", flush = True)
        time.sleep(DELAY)
    print()

def load_user():
    if not os.path.exists(USER_FILE):
        return None
    try:
        with open(USER_FILE, "r", encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return None

def save_user():
    with open(USER_FILE, "w", encoding='utf-8') as f:
        json.dump(USER, f, ensure_ascii=False, indent=2)

def first_meeting():
    say('Вітаю вас! Яка чудова зустріч! Чи можете ви представитися?')
    name = input('Ти: ').strip or 'Друже'
    USER.update({
        'name': name,
        'favorite': None,
        'visits': 1,
    })
    save_user()
    say(f'Приємно познайомитись, {name}! Не хвилюйтесь, я запам`ятав!')

def do_add_note(user_text):
    parts = user_text.split(maxsplit=1)
    if len(parts) < 2:
        return 'Що записати? Просто скажи!'
    stamp = datetime.now().strftime('%d.%m %H.%M')
    with open(NOTES_FILE, 'a', encoding='utf-8') as f:
        f.write(f'{stamp} - {parts[1]}\n')
    return 'Готово!'

def do_read_notes():
    if not os.path.exists(NOTES_FILE):
        return 'Щось не пригадую такого!'
    with open(NOTES_FILE, 'r', encoding='utf-8') as f:
        lines = f.read().strip().splitlines()
    numbered = [f'{i}. {ln}' for i , ln in enumerate(lines,1)]
    return 'Твої нотатки: \n' + '\n'.join(numbered)

def do_clear_notes():
    if os.path.exists(NOTES_FILE):
        os.remove(NOTES_FILE)
    return 'Очистка пам`яті пройшла успішно...'


def do_greeting(user_text):
    return random.choice(GREETINGS[MOOD]).format(name=USER["name"])

def do_my_name(user_text):
    return f"Тебе звати {USER['name']}"

def do_favorite(user_text):
    topic = user_text.lower().split("тема", 1)[1].strip(" —-:")
    if not topic:
        return "Напиши: моя улюблена тема — космос"
    USER["favorite"] = topic
    save_user()
    return f"Запамятав: тобі подобається {topic}!"


def do_time(user_text):
    return 'Зараз ' + datetime.now().strftime("%H:%M") + '!~'

def do_joke(user_text):
    return random.choice(JOKES)

def do_help(user_text):
    return "Можливості: привітання, час, жарт, записати ..., мої нотатки, вихід, та гарно проведений час!~"

# def do_movies():
#     return f'Я вважаю що вам варто подивитися фільм <<' + random.choice(MOVIES) + '>>'
# def do_food():
#     return f'Страва дня - ' + random.choice(FOOD) + '!'

# ACTIONS = {
#     'greeting' : do_greeting,
#     'time' : do_time,
#     'joke' : do_joke,
#     'help' : do_help,
#     # 'movies' : do_movies,
#     # 'food' : do_food
# }

ACTIONS = {
    "greeting": do_greeting,
    "time": do_time,
    "joke": do_joke,
    "help": do_help,
    "add_note": do_add_note,
    "read_notes": do_read_notes,
    "clear_notes": do_clear_notes,
    "my_name": do_my_name,
    "favorite": do_favorite,
}

def analyze(user_text):
    text = user_text.lower()
    for topic, words in TOPICS.items():
        for word in words:
            if word in text:
                return topic
    return 'unknown'

def main():
    loaded = load_user()
    if loaded is None:
        first_meeting()
    else:
        USER.update(loaded)
        USER["visits"] = USER.get("visits", 0) + 1
        save_user()
        say(f"Вітаю вас вже {USER['visits']} раз, {USER['name']}! ")
        if USER.get('favorite'):
            say(f"Якщо я не помиляюсь - тобі подобається {USER['favorite']}")
        say("Напиши <<допомога>> щоб побачити команди!")

    # say(f'Вітаю вас! Я {NAME}! Радий познайомитися! Зараз я {MOOD}. Як поживаєте?')
    # say('Для інструкцій використання - напишіть <<допомога>>.')
    while True:
        user_text = input('Ти: ')
        topic = analyze(user_text)
        if topic == 'exit':
            say('Не забувайте про усмішку! До зустрічі згодом!~')
            break
        action = ACTIONS.get(topic)
        if action:
            say(action(user_text))
        else:
            say('Перепрошую, не до кінця зрозумів! Напевно ви очікуєте від мене більшого ніж я вмію! Ха-ха!~')

if __name__ == '__main__':
    main()