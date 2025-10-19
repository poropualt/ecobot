import telebot
    

bot = telebot.TeleBot("8353229828:AAHMKp81iO0Bgc33AcadyOMEDbApRYP6fzo")
 
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я ecobot, ты будешь получать поинты за помощь природе.")
    
@bot.message_handler(commands=['help'])
def send_help(message):
    bot.reply_to(message, "вот команды: /help - список команд ,/start - запустить боты, /points - поинты за помощь природе")
    
@bot.message_handler(commands=['points'])
def send_points(message):
    bot.reply_to(message, '1).посадка деревьев(за 1 дерево) - 20 поинтов;2).чистить лес от мусора - 20 поинтов;')

    
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
    
bot.polling()