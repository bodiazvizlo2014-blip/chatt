import asyncio
from pywebio import start_server
from pywebio.input import *
from pywebio.output import *
from pywebio.session import defer_call, info as session_info, run_async

# Список для зберігання всіх повідомлень та активних користувачів
chat_msgs = []  # тут будуть кортежі (ім'я, текст)
online_users = set()


async def main():
    global chat_msgs

    put_markdown("## 💬 Мій онлайн чат")

    # Створюємо зону для повідомлень, яка може прокручуватися
    msg_box = output()
    put_scrollable(msg_box, height=300, keep_bottom=True)

    # Запитуємо ім'я користувача
    nickname = await input("Вхід у чат", placeholder="Ваше ім'я", required=True)
    online_users.add(nickname)
    chat_msgs.append(('📢', f"'{nickname}' приєднався до чату"))

    # Функція для оновлення вікна повідомлень
    async def refresh_msg():
        last_idx = len(chat_msgs)
        while True:
            await asyncio.sleep(0.5)  # перевіряємо нові повідомлення кожні пів секунди
            for m in chat_msgs[last_idx:]:
                msg_box.append(put_markdown(f"**{m[0]}**: {m[1]}"))
            last_idx = len(chat_msgs)

    run_async(refresh_msg())  # запускаємо оновлення у фоні

    # Цикл для відправки повідомлень
    while True:
        data = await input_group("Написати повідомлення", [
            input(name="msg", placeholder="Текст...", required=True)
        ])
        chat_msgs.append((nickname, data['msg']))


if __name__ == '__main__':
    start_server(main, port=8080, debug=True)
