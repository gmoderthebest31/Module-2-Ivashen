from telebot import TeleBot
import db
from time import sleep


game = False
night = False
TOKEN = ""
bot = TeleBot(TOKEN)


@bot.message_handler(func=lambda m: m.text.lower() == 'начать игру' and m.chat.type == 'private')
def send_text(message):
    bot.send_message(message.chat.id, f'{message.from_user.first_name} играет')
    bot.send_message(message.from_user.id, 'Вы добавлены в игру')
    db.insert_player(message.from_user.id,
                     username=message.from_user.first_name)
    
@bot.message_handler(commands=['kill'])
def kill(message):
    username = ' '.join(message.text.split(' ')[1:])
    usernames = db.get_all_alive()
    mafia_usernames = db.get_mafia_usernames
    if night and message.from_user.first_name in mafia_usernames:
    if not username in usernames:
        bot.send_message()
        return
    voted = db.vote('mafia_vote', username, message.from_user.id)
    if voted:
        bot.send_message('Ваш голос учтён!')
        return
    bot.send_message()
bot.send_message()


@bot.message_handler(commands=["play"])
def game_on(message):
    if not game:
        bot.send_message(
            message.chat.id, text='если вы хотите начать игру, напишите "начать игру" в лс')


@bot.message_handler(commands=["game"])
def game_start(message):
    global game
    players = db.players_amount()
    if players >= 5 and not game:
        db.set_roles(players)
        players_roles = db.get_players_roles()
        mafia_usernames = db.get_mafia_usernames()
        for player_id, role in players_roles:
            bot.send_message(player_id, text=role)
            if role == 'mafia':
                bot.send_message(player_id,
                                 text=f'Все члены мафии:\n{mafia_usernames}')
        game = True
        bot.send_message(message.chat.id, text='игра началась!')
        return
    bot.send_message(message.chat.id, text='недостаточно игроков!')

@bot.message_handler(commands=['kick'])
def kick(message):
    username = ' '.join(message.text.split(' ')[1:])
    usernames = db.get_all_alive()
    if not night:
        if not username in usernames:
            bot.send_message(message.chat.id, 'Такого имени нет!')
            return
        voted = db.vote("citizen_vote", username, message.from_user.id)
        if voted:
            bot.send_message(message.chat.id, 'Ваш голос учтён')
            return
        bot.send_message(message.chat.id, 'У вас больше нет права голосовать!')
        return
    bot.send_message(
        message.chat.id, 'Сейчас ночь - вы не можете никого выгнать!')

def get_killed(night):
    if not night:
        username_killed = db.citizens_kill()
        return f'Горожане выгнали: {username_killed}'
    username_killed = db.mafia_kill()
    return f'Мафия убила: {username_killed}'

def game_loop(message):
    global night, game
    bot.send_message(
        message.chat.id, "Добро пожаловать в игру! Вам даётся 1 минута, чтобы познакомиться")
    sleep(60)
    while True:
        bot.send_message(message.chat.id, '')
        msg = get_killed(night)
        bot.send_message(message.chat.id, msg)
        if not night:
            bot.send_message(message.chat.id, 'Город засыпает, просыпается мафия - Наступила ночь')
        else:
            bot.send_message(message.chat.id, 'Город просыпается. Наступил день')
        winner = db.check_winner()
        #ыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыыы
        db.'''ыыыыыы'''(dead=False)
        night = not night
        alive = db.get_all_alive()
        alive = '\n'.join(alive)
        bot.send_message(message.chat.id, text=f'В игре: \n(alive)')
        sleep(60)

if __name__ == "main":
    bot.infinity_polling()