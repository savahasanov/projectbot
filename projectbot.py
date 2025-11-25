import telebot
from telebot import types
import datetime
import threading
import time
import sqlite3

# Замените 'YOUR_BOT_TOKEN' на реальный токен вашего бота
BOT_TOKEN = '8434530971:AAHxuyyIsx3pedua-rOfChHLoaBKC2AyiSM'
bot = telebot.TeleBot(BOT_TOKEN)
olympiads = {
    'lomonosov': {
        'name': 'Олимпиада школьников «Ломоносов»',
        'level': 1,
        'registration_start': '01.11.2025',
        'registration_end': '06.12.2025',
        'qualifying_start': '29.11.2025',
        'qualifying_end': '06.12.2025',
        'final_date': 'Пока неизвестно'
    },
    'spbu_math': {
        'name': 'Олимпиада школьников СпбГУ',
        'level': 1,
        'registration_start': '25.10.2025',
        'registration_end': '14.12.2025',
        'qualifying_start': '25.10.2025',
        'qualifying_end': '14.12.2025',
        'final_date': 'Пока неизвестно'
    },
    'high_st': {
        'name': 'Олимпиада «Высшая проба»',
        'level': 1,
        'registration_start': '20.08.2025',
        'registration_end': '20.10.2025',
        'qualifying_start': '08.11.2025',
        'qualifying_end': '12.11.2025',
        'final_date': 'Пока неизвестно'
    },
    'fizteh': {
        'name': 'Олимпиада «Физтех»',
        'level': 2,
        'registration_start': '09.09.2025',
        'registration_end': '31.10.2025',
        'qualifying_start': '12.10.2025',
        'qualifying_end': '01.11.2025',
        'final_date': '15.02.2026'
    },
    'rosatom': {
        'name': 'Олимпиада «Росатом»',
        'level': 2,
        'registration_start': '01.10.2025',
        'registration_end': '21.12.2025',
        'qualifying_start': '16.11.2025',
        'qualifying_end': '21.12.2025',
        'final_date': '08.02.2026'
    },

    'msu_mathematical': {
        'name': 'Олимпиада «Покори Воробьёвы горы!»',
        'level': 1,
        'registration_start': 'Пока неизвестно',
        'registration_end': 'Пока неизвестно',
        'qualifying_start': 'Пока неизвестно',
        'qualifying_end': 'Пока неизвестно',
        'final_date': 'Пока неизвестно'
    },
    'omsa': {
        'name': 'Открытая олимпиада по математике',
        'level': 3,
        'registration_start': '01.09.2025',
        'registration_end': '19.01.2026',
        'qualifying_start': '17.01.2026',
        'qualifying_end': '19.01.2026',
        'final_date': '14.03.2026'
    },
    'formula_edinstva': {
        'name': 'Олимпиада «Формула Единства»',
        'level': 2,
        'registration_start': '01.09.2025',
        'registration_end': '05.11.2025',
        'qualifying_start': '15.10.2025',
        'qualifying_end': '05.11.2025',
        'final_date': 'Пока неизвестно'
    },
    'vsesibirskaya': {
        'name': 'Всесибирская олимпиада школьников',
        'level': 2,
        'registration_start': '29.09.2025',
        'registration_end': '17.10.2025',
        'qualifying_start': '19.10.2025',
        'qualifying_end': '19.10.2025',
        'final_date': '15.02.2026'
    },
    'innopolis_open': {
        'name': 'Innopolis Open',
        'level': 2,
        'registration_start': '01.09.2025',
        'registration_end': '03.11.2025',
        'qualifying_start': '03.11.2025',
        'qualifying_end': '09.11.2025',
        'final_date': '27.02.2026'
    },
    'verchenko': {
        'name': 'Олимпиада имени И.Я.Верченко',
        'level': 2,
        'registration_start': '01.09.2025',
        'registration_end': '01.11.2025',
        'qualifying_start': '01.11.2025',
        'qualifying_end': '23.11.2025',
        'final_date': '30.11.2025'
    },
    'izumrud': {
        'name': 'Олимпиада «Изумруд»',
        'level': 3,
        'registration_start': '01.09.2025',
        'registration_end': '18.01.2026',
        'qualifying_start': '20.09.2025',
        'qualifying_end': '18.01.2026',
        'final_date': 'Пока неизвестно'
    },
    'futurescience': {
        'name': '«Будущие исследователи - будущее науки»',
        'level': 3,
        'registration_start': '01.09.2025',
        'registration_end': '08.11.2025',
        'qualifying_start': '08.11.2025',
        'qualifying_end': '05.12.2025',
        'final_date': '18.01.2026'
    },
    'moscow_olympiad': {
        'name': 'Московская олимпиада школьников',
        'level': 1,
        'registration_start': '01.09.2025',
        'registration_end': '15.03.2026',
        'qualifying_start': '15.03.2026',
        'qualifying_end': '15.03.2026',
        'final_date': '28.03.2026'
    },
    'ommo': {
        'name': 'Объединенная межвузовская математическая олимпиада (ОММО)',
        'level': 2,
        'registration_start': 'Пока неизвестно',
        'registration_end': 'Пока неизвестно',
        'qualifying_start': 'Пока неизвестно',
        'qualifying_end': 'Пока неизвестно',
        'final_date': 'Пока неизвестно'
    },
    'kurchatov': {
        'name': 'Олимпиада «Курчатов»',
        'level': 2,
        'registration_start': 'Пока неизвестно',
        'registration_end': 'Пока неизвестно',
        'qualifying_start': 'Пока неизвестно',
        'qualifying_end': 'Пока неизвестно',
        'final_date': 'Пока неизвестно'
    },
    'step_into_future': {
        'name': 'Олимпиада «Шаг в будущее»',
        'level': 3,
        'registration_start': '01.09.2025',
        'registration_end': '15.12.2025',
        'qualifying_start': '10.10.2025',
        'qualifying_end': '15.12.2025',
        'final_date': 'Пока неизвестно'
    },
    'yumsh': {
        'name': 'Олимпиада Юношеской математической школы (ЮМШ)',
        'level': 2,
        'registration_start': '01.09.2025',
        'registration_end': '14.09.2025',
        'qualifying_start': '14.09.2025',
        'qualifying_end': '04.10.2025',
        'final_date': '14.12.2025'
    },
    'tournament_lomonosov': {
        'name': 'Турнир имени М.В. Ломоносова',
        'level': 2,
        'registration_start': '13.09.2025',
        'registration_end': '27.09.2025',
        'event_date': '28.09.2025'
    },
    'belchonok': {
        'name': 'Олимпиада «Бельчонок»',
        'level': 3,
        'registration_start': '01.09.2025',
        'registration_end': '13.01.2026',
        'qualifying_start': '01.10.2025',
        'qualifying_end': '13.01.2026',
        'final_date': '15.02.2026'
    }
}


class Database:
    def __init__(self, db_name='olympiad_bot.db'):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                subscribed INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_olympiads (
                user_id INTEGER,
                olympiad_id TEXT,
                PRIMARY KEY (user_id, olympiad_id),
                FOREIGN KEY (user_id) REFERENCES users (user_id)
            )
        ''')

        # Создаем таблицу reminders_sent
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reminders_sent (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                olympiad_id TEXT,
                event_type TEXT,
                event_date TEXT,
                sent_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (user_id)
            )
        ''')

        # Проверяем существует ли колонка reminder_type, если нет - добавляем
        cursor.execute("PRAGMA table_info(reminders_sent)")
        columns = [column[1] for column in cursor.fetchall()]

        if 'reminder_type' not in columns:
            print("🔧 Добавляем колонку reminder_type в таблицу reminders_sent...")
            cursor.execute('''
                ALTER TABLE reminders_sent ADD COLUMN reminder_type TEXT DEFAULT 'scheduled'
            ''')

        self.conn.commit()

    def add_user(self, user_id, username, first_name):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO users (user_id, username, first_name, subscribed)
            VALUES (?, ?, ?, 1)
        ''', (user_id, username, first_name))
        self.conn.commit()

    def subscribe_to_olympiad(self, user_id, olympiad_id):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO user_olympiads (user_id, olympiad_id)
            VALUES (?, ?)
        ''', (user_id, olympiad_id))
        self.conn.commit()

    def unsubscribe_from_olympiad(self, user_id, olympiad_id):
        cursor = self.conn.cursor()
        cursor.execute('''
            DELETE FROM user_olympiads 
            WHERE user_id = ? AND olympiad_id = ?
        ''', (user_id, olympiad_id))
        self.conn.commit()

    def get_user_olympiads(self, user_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT olympiad_id FROM user_olympiads WHERE user_id = ?', (user_id,))
        return [row[0] for row in cursor.fetchall()]

    def get_subscribed_users_for_olympiad(self, olympiad_id):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT u.user_id FROM users u
            JOIN user_olympiads uo ON u.user_id = uo.user_id
            WHERE u.subscribed = 1 AND uo.olympiad_id = ?
        ''', (olympiad_id,))
        return [row[0] for row in cursor.fetchall()]

    def is_reminder_sent(self, user_id, olympiad_id, event_type, event_date, reminder_type=None):
        cursor = self.conn.cursor()
        if reminder_type:
            cursor.execute('''
                SELECT 1 FROM reminders_sent 
                WHERE user_id = ? AND olympiad_id = ? AND event_type = ? AND event_date = ? AND reminder_type = ?
            ''', (user_id, olympiad_id, event_type, event_date, reminder_type))
        else:
            cursor.execute('''
                SELECT 1 FROM reminders_sent 
                WHERE user_id = ? AND olympiad_id = ? AND event_type = ? AND event_date = ?
            ''', (user_id, olympiad_id, event_type, event_date))
        return cursor.fetchone() is not None

    def mark_reminder_sent(self, user_id, olympiad_id, event_type, event_date, reminder_type='scheduled'):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO reminders_sent (user_id, olympiad_id, event_type, event_date, reminder_type)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, olympiad_id, event_type, event_date, reminder_type))
        self.conn.commit()


# Инициализация базы данных
db = Database()


def parse_russian_date(date_str):
    """Парсит дату в формате дд.мм.гггг"""
    try:
        return datetime.datetime.strptime(date_str, '%d.%m.%Y').date()
    except ValueError:
        raise ValueError(f"Неверный формат даты: {date_str}. Ожидается дд.мм.гггг")


def check_immediate_reminders(user_id, olympiad_id):
    """Проверяет и отправляет напоминания сразу после подписки"""
    if olympiad_id not in olympiads:
        return 0

    olympiad = olympiads[olympiad_id]
    today = datetime.datetime.now().date()
    reminders_sent = 0

    print(f"🔍 Проверка срочных напоминаний для {olympiad['name']}")
    print(f"📅 Сегодня: {today}")

    # События для проверки
    events_to_check = [
        ('registration_start', 'Начало регистрации'),
        ('registration_end', 'Конец регистрации'),
        ('qualifying_start', 'Начало отборочного этапа'),
        ('qualifying_end', 'Конец отборочного этапа'),
        ('final_date', 'Заключительный этап')
    ]

    for event_key, event_name in events_to_check:
        if event_key in olympiad and olympiad[event_key] not in ['уточняется', 'неизвестно', 'будет позже']:
            try:
                event_date = olympiad[event_key]
                event_date_obj = parse_russian_date(event_date)
                days_until_event = (event_date_obj - today).days

                print(f"  📅 {event_name}: {event_date} (через {days_until_event} дней)")

                # Проверяем, если до события осталось 1 или 3 дня
                if days_until_event in [1, 3]:
                    # Проверяем, не было ли уже отправлено такое же напоминание
                    if not db.is_reminder_sent(user_id, olympiad_id, event_name, event_date, 'immediate'):
                        print(f"  ✅ Найдено событие за {days_until_event} дня!")
                        send_immediate_reminder(user_id, olympiad_id, olympiad, event_name, event_date,
                                                days_until_event)
                        reminders_sent += 1
                    else:
                        print(f"  ⏭️ Напоминание уже отправлено ранее")
                else:
                    print(f"  ⏭️ До события {days_until_event} дней (не 1 или 3)")

            except ValueError as e:
                print(f"  ❌ Ошибка парсинга даты: {e}")
                continue

    print(f"📤 Отправлено срочных напоминаний: {reminders_sent}")
    return reminders_sent


def send_immediate_reminder(user_id, olympiad_id, olympiad, event_name, event_date, days_before):
    """Отправляет напоминание сразу после подписки"""
    level_text = {
        1: "Ⅰ уровень",
        2: "Ⅱ уровень",
        3: "Ⅲ уровень"
    }.get(olympiad.get('level', 3), "Ⅲ уровень")

    day_word = "день" if days_before == 1 else "дня"

    message = f"""
🔔 *Срочное напоминание!*
🏆 *{olympiad['name']}* ({level_text})

*{event_name}* уже через *{days_before} {day_word}!*
📅 Дата: *{event_date}*

*Предмет:* математика

💡 *Вы только что подписались на эту олимпиаду, и мы сразу хотим вас предупредить о ближайшем событии!*
"""

    try:
        bot.send_message(user_id, message, parse_mode='Markdown')
        # Отмечаем, что напоминание отправлено (тип 'immediate')
        db.mark_reminder_sent(user_id, olympiad_id, event_name, event_date, 'immediate')
        print(f"  ✅ Срочное напоминание отправлено пользователю {user_id}")
    except Exception as e:
        print(f"  ❌ Ошибка отправки срочного напоминания пользователю {user_id}: {e}")


def check_and_send_reminders():
    """Проверяет даты и отправляет напоминания в 10 утра"""
    today = datetime.datetime.now().date()
    current_time = datetime.datetime.now().time()

    # Проверяем, что сейчас 10 утра (с небольшим допуском)
    if not (9 <= current_time.hour <= 11):
        print(f"⏰ Сейчас {current_time.strftime('%H:%M')} - не время для отправки напоминаний (ждем 10 утра)")
        return

    print(
        f"🔍 Проверка запланированных напоминаний на дату: {today.strftime('%d.%m.%Y')} в {current_time.strftime('%H:%M')}")

    reminders_sent = 0

    for olympiad_id, olympiad in olympiads.items():
        # Определяем события для проверки - за 1 и 3 дня
        events = []

        # Регистрация
        if 'registration_start' in olympiad:
            events.append(('Начало регистрации', olympiad['registration_start'], 1))
            events.append(('Начало регистрации', olympiad['registration_start'], 3))

        if 'registration_end' in olympiad:
            events.append(('Конец регистрации', olympiad['registration_end'], 1))
            events.append(('Конец регистрации', olympiad['registration_end'], 3))

        # Отборочный этап
        if 'qualifying_start' in olympiad:
            events.append(('Начало отборочного этапа', olympiad['qualifying_start'], 1))
            events.append(('Начало отборочного этапа', olympiad['qualifying_start'], 3))

        if 'qualifying_end' in olympiad:
            events.append(('Конец отборочного этапа', olympiad['qualifying_end'], 1))
            events.append(('Конец отборочного этапа', olympiad['qualifying_end'], 3))

        # Заключительный этап - только одна дата
        if 'final_date' in olympiad and olympiad['final_date'] not in ['уточняется', 'неизвестно', 'будет позже']:
            events.append(('Заключительный этап', olympiad['final_date'], 1))
            events.append(('Заключительный этап', olympiad['final_date'], 3))

        for event_name, event_date, days_before in events:
            try:
                # Пропускаем неизвестные даты
                if event_date in ['уточняется', 'неизвестно', 'будет позже']:
                    continue

                event_date_obj = parse_russian_date(event_date)
                days_until_event = (event_date_obj - today).days

                if days_until_event == days_before:
                    send_scheduled_reminder_for_olympiad(olympiad_id, olympiad, event_name, event_date, days_before)
                    reminders_sent += 1
                    print(f"✅ Найдено событие: {event_name} для {olympiad['name']} за {days_before} день(дня)")
            except ValueError as e:
                print(f"❌ Ошибка парсинга даты: {e}")
                continue

    print(f"📤 Отправлено запланированных напоминаний: {reminders_sent}")


def send_scheduled_reminder_for_olympiad(olympiad_id, olympiad, event_name, event_date, days_before):
    """Отправляет запланированные напоминания в 10 утра"""
    users = db.get_subscribed_users_for_olympiad(olympiad_id)

    level_text = {
        1: "Ⅰ уровень",
        2: "Ⅱ уровень",
        3: "Ⅲ уровень"
    }.get(olympiad.get('level', 3), "Ⅲ уровень")

    # Определяем правильное склонение для слова "день"
    day_word = "день" if days_before == 1 else "дня"

    message = f"""
🔔 *Напоминание: {event_name}*
🏆 *{olympiad['name']}* ({level_text})

До события осталось: *{days_before} {day_word}*
📅 Дата: *{event_date}*

*Предмет:* математика

⏰ *Ежедневное напоминание в 10:00*
"""

    for user_id in users:
        # Проверяем, не было ли уже отправлено запланированное напоминание
        if not db.is_reminder_sent(user_id, olympiad_id, event_name, event_date, 'scheduled'):
            try:
                bot.send_message(user_id, message, parse_mode='Markdown')
                db.mark_reminder_sent(user_id, olympiad_id, event_name, event_date, 'scheduled')
                print(f"  ✅ Запланированное напоминание отправлено пользователю {user_id}")
            except Exception as e:
                print(f"  ❌ Ошибка отправки пользователю {user_id}: {e}")


def reminder_checker():
    """Функция для проверки напоминаний каждый час с акцентом на 10 утра"""
    while True:
        try:
            # Проверяем текущее время
            now = datetime.datetime.now()
            print(f"⏰ Проверка в {now.strftime('%d.%m.%Y %H:%M')}")

            # Проверяем и отправляем напоминания (функция сама проверит время)
            check_and_send_reminders()

            # Ждем 1 час до следующей проверки
            print("💤 Ожидание 1 час до следующей проверки...")
            time.sleep(60 * 60)  # 1 час

        except Exception as e:
            print(f"❌ Ошибка в reminder_checker: {e}")
            time.sleep(3600)  # Ждем 1 час при ошибке


# Обработчик команды /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    db.add_user(message.from_user.id, message.from_user.username, message.from_user.first_name)

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton('📅 Все олимпиады')
    item2 = types.KeyboardButton('⭐ Мои олимпиады')
    item3 = types.KeyboardButton('🚫 Управление подписками')
    item4 = types.KeyboardButton('ℹ️ Помощь')
    markup.add(item1, item2, item3, item4)

    bot.send_message(
        message.chat.id,
        f"Привет, {message.from_user.first_name}! 👋\n"
        "Я бот-напоминалка олимпиад РСОШ по математике.\n\n"
        "💡 *Особенности напоминаний:*\n"
        "• Сразу после подписки - уведомления за 1 и 3 дня\n"
        "• Ежедневно в 10:00 - обычные напоминания\n\n"
        "Выберите действие:",
        reply_markup=markup,
        parse_mode='Markdown'
    )


# Обработчик текстовых сообщений (кнопок)
@bot.message_handler(func=lambda message: True)
def handle_text(message):
    if message.text == '📅 Все олимпиады':
        send_olympiads_list(message.chat.id)
    elif message.text == '⭐ Мои олимпиады':
        show_user_olympiads(message.chat.id)
    elif message.text == '🚫 Управление подписками':
        show_subscription_management(message.chat.id)
    elif message.text == 'ℹ️ Помощь':
        send_help(message.chat.id)
    else:
        bot.send_message(message.chat.id, "Используйте кнопки меню для навигации 📱")


def send_olympiads_list(chat_id):
    """Показывает список всех олимпиад"""
    markup = types.InlineKeyboardMarkup()

    # Сортируем олимпиады по уровню и названию
    sorted_olympiads = sorted(olympiads.items(), key=lambda x: (x[1]['level'], x[1]['name']))

    for olympiad_id, olympiad in sorted_olympiads:
        # Выбираем медаль в зависимости от уровня
        if olympiad['level'] == 1:
            medal = "🏅"
        elif olympiad['level'] == 2:
            medal = "🥈"
        else:
            medal = "🥉"

        button = types.InlineKeyboardButton(
            f"{medal} {olympiad['name'][:35]}...",
            callback_data=f"olympiad_{olympiad_id}"
        )
        markup.add(button)

    bot.send_message(
        chat_id,
        "📋 *Список олимпиад РСОШ по математике*\n\n"
        "🏅 *1 уровень* - самые престижные олимпиады\n"
        "🥈 *2 уровень* - олимпиады высокого уровня\n"
        "🥉 *3 уровень* - олимпиады, дающие льготы в отдельные вузы\n\n"
        "💡 *Напоминания:*\n"
        "• Сразу после подписки - за 1 и 3 дня\n"
        "• Ежедневно в 10:00 - обычные напоминания\n\n"
        "Выберите олимпиаду для просмотра деталей:",
        reply_markup=markup,
        parse_mode='Markdown'
    )


def show_user_olympiads(chat_id):
    """Показывает олимпиады, на которые подписан пользователь"""
    user_olympiads = db.get_user_olympiads(chat_id)

    if not user_olympiads:
        bot.send_message(
            chat_id,
            "❌ Вы еще не подписаны ни на одну олимпиаду.\n\n"
            "Нажмите «📅 Все олимпиады» чтобы просмотреть список и подписаться.",
            parse_mode='Markdown'
        )
        return

    markup = types.InlineKeyboardMarkup()

    for olympiad_id in user_olympiads:
        if olympiad_id in olympiads:
            olympiad = olympiads[olympiad_id]
            # Выбираем медаль в зависимости от уровня
            if olympiad['level'] == 1:
                medal = "🏅"
            elif olympiad['level'] == 2:
                medal = "🥈"
            else:
                medal = "🥉"

            button = types.InlineKeyboardButton(
                f"{medal} {olympiad['name'][:35]}...",
                callback_data=f"olympiad_{olympiad_id}"
            )
            markup.add(button)

    bot.send_message(
        chat_id,
        f"⭐ *Ваши олимпиады* ({len(user_olympiads)})\n\n"
        "Выберите олимпиаду для просмотра деталей:",
        reply_markup=markup,
        parse_mode='Markdown'
    )


def show_subscription_management(chat_id):
    """Показывает управление подписками"""
    user_olympiads = db.get_user_olympiads(chat_id)

    if not user_olympiads:
        bot.send_message(
            chat_id,
            "❌ Вы еще не подписаны ни на одну олимпиаду.\n\n"
            "Нажмите «📅 Все олимпиады» чтобы просмотреть список и подписаться.",
            parse_mode='Markdown'
        )
        return

    markup = types.InlineKeyboardMarkup()

    for olympiad_id in user_olympiads:
        if olympiad_id in olympiads:
            olympiad = olympiads[olympiad_id]
            button = types.InlineKeyboardButton(
                f"❌ {olympiad['name'][:35]}...",
                callback_data=f"unsubscribe_{olympiad_id}"
            )
            markup.add(button)

    # Кнопка назад к моим олимпиадам
    markup.add(types.InlineKeyboardButton("🔙 Назад к моим олимпиадам", callback_data="back_to_my_olympiads"))

    bot.send_message(
        chat_id,
        f"🚫 *Управление подписками*\n\n"
        f"Вы подписаны на *{len(user_olympiads)}* олимпиад.\n"
        "Нажмите на олимпиаду чтобы отписаться:",
        reply_markup=markup,
        parse_mode='Markdown'
    )


def show_olympiad_details(chat_id, olympiad_id, message_id=None):
    """Показывает детали олимпиады"""
    if olympiad_id not in olympiads:
        bot.send_message(chat_id, "❌ Олимпиада не найдена.")
        return

    olympiad = olympiads[olympiad_id]
    user_olympiads = db.get_user_olympiads(chat_id)
    is_subscribed = olympiad_id in user_olympiads

    level_text = {
        1: "Ⅰ уровень (самый высокий)",
        2: "Ⅱ уровень",
        3: "Ⅲ уровень"
    }.get(olympiad.get('level', 3), "Ⅲ уровень")

    # Форматируем даты
    dates_text = ""
    if olympiad.get('registration_start'):
        dates_text += f"📝 *Регистрация:* {olympiad['registration_start']} - {olympiad.get('registration_end', '?')}\n"
    if olympiad.get('qualifying_start'):
        dates_text += f"🎯 *Отборочный этап:* {olympiad['qualifying_start']} - {olympiad.get('qualifying_end', '?')}\n"
    if olympiad.get('final_date'):
        dates_text += f"🏆 *Заключительный этап:* {olympiad['final_date']}\n"

    markup = types.InlineKeyboardMarkup()

    if is_subscribed:
        markup.add(types.InlineKeyboardButton("❌ Отписаться", callback_data=f"unsubscribe_{olympiad_id}"))
    else:
        markup.add(types.InlineKeyboardButton("✅ Подписаться", callback_data=f"subscribe_{olympiad_id}"))

    # Только кнопка "Назад к списку"
    markup.add(types.InlineKeyboardButton("🔙 Назад к списку", callback_data="back_to_list"))

    message_text = f"""
🏆 *{olympiad['name']}*

*Уровень:* {level_text}
*Статус подписки:* {'✅ Подписан' if is_subscribed else '❌ Не подписан'}

{dates_text}
💡 *Напоминания:*
• Сразу после подписки - за 1 и 3 дня
• Ежедневно в 10:00 - обычные напоминания
"""

    if message_id:
        try:
            bot.edit_message_text(
                message_text,
                chat_id,
                message_id,
                reply_markup=markup,
                parse_mode='Markdown'
            )
        except:
            bot.send_message(chat_id, message_text, reply_markup=markup, parse_mode='Markdown')
    else:
        bot.send_message(chat_id, message_text, reply_markup=markup, parse_mode='Markdown')


def send_help(chat_id):
    """Отправляет справку"""
    help_text = """
🤖 *Помощь по боту*

*Основные функции:*
📅 *Все олимпиады* - просмотр полного списка олимпиад
⭐ *Мои олимпиады* - олимпиады, на которые вы подписаны
🚫 *Управление подписками* - отписка от олимпиад

*Как работают напоминания:*
🔔 *Сразу после подписки* - приходят уведомления за 1 и 3 дня до событий
⏰ *Ежедневно в 10:00* - обычные напоминания за 1 и 3 дня до:
   - Начала и окончания регистрации
   - Начала и окончания отборочного этапа  
   - Заключительного этапа

*Уровни олимпиад:*
🏅 1 уровень - самые престижные олимпиады
🥈 2 уровень - олимпиады высокого уровня
🥉 3 уровень - олимпиады, дающие льготы в отдельные вузы

Для начала работы нажмите «📅 Все олимпиады» и выберите интересующие вас олимпиады!
"""

    bot.send_message(chat_id, help_text, parse_mode='Markdown')


# Обработчик callback-запросов
@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    try:
        if call.data.startswith('olympiad_'):
            olympiad_id = call.data.replace('olympiad_', '')
            show_olympiad_details(call.message.chat.id, olympiad_id, call.message.message_id)

        elif call.data.startswith('subscribe_'):
            olympiad_id = call.data.replace('subscribe_', '')
            user_id = call.from_user.id

            # Подписываем пользователя
            db.subscribe_to_olympiad(user_id, olympiad_id)
            bot.answer_callback_query(call.id, f"✅ Подписались на {olympiads[olympiad_id]['name']}")

            print(f"🎯 Пользователь {user_id} подписался на {olympiads[olympiad_id]['name']}")

            # Проверяем и отправляем срочные напоминания
            immediate_reminders = check_immediate_reminders(user_id, olympiad_id)

            # Отправляем только подтверждение подписки, без информации о количестве напоминаний
            if immediate_reminders == 0:
                bot.send_message(
                    user_id,
                    f"✅ Вы подписались на *{olympiads[olympiad_id]['name']}*\n\n"
                    "📅 Ближайшие события будут приходить за 1 и 3 дня.\n"
                    "⏰ Ежедневно в 10:00 вы будете получать напоминания!",
                    parse_mode='Markdown'
                )

            # Обновляем сообщение с деталями олимпиады
            show_olympiad_details(call.message.chat.id, olympiad_id, call.message.message_id)

        elif call.data.startswith('unsubscribe_'):
            olympiad_id = call.data.replace('unsubscribe_', '')
            db.unsubscribe_from_olympiad(call.from_user.id, olympiad_id)
            bot.answer_callback_query(call.id, f"❌ Отписались от {olympiads[olympiad_id]['name']}")
            # Обновляем сообщение с деталями олимпиады
            show_olympiad_details(call.message.chat.id, olympiad_id, call.message.message_id)

        elif call.data == 'back_to_list':
            bot.delete_message(call.message.chat.id, call.message.message_id)
            send_olympiads_list(call.message.chat.id)

        elif call.data == 'back_to_my_olympiads':
            bot.delete_message(call.message.chat.id, call.message.message_id)
            show_user_olympiads(call.message.chat.id)

    except Exception as e:
        print(f"❌ Ошибка в обработчике callback: {e}")
        bot.answer_callback_query(call.id, "❌ Произошла ошибка")


# Запуск бота
if __name__ == '__main__':
    print("=" * 50)
    print("🤖 БОТ ЗАПУЩЕН")
    print("=" * 50)
    print("Режим напоминаний:")
    print("✅ Сразу после подписки - уведомления за 1 и 3 дня")
    print("⏰ Ежедневно в 10:00 - обычные напоминания")
    print("=" * 50)

    # Запускаем поток для проверки напоминаний
    reminder_thread = threading.Thread(target=reminder_checker)
    reminder_thread.daemon = True
    reminder_thread.start()

    try:
        bot.polling(none_stop=True)
    except Exception as e:
        print(f"❌ Ошибка при запуске бота: {e}")