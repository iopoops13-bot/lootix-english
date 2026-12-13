"""Программа Lootix English: 100 уроков, три уровня. Слова и переводы написаны вручную.
Транскрипция генерируется автоматически словарём произношения espeak-ng (британский вариант).
Сборка: ../lootix-mini/.venv/bin/python -W ignore build/curriculum.py  ->  site/lessons.js
"""
import json
import os
import re

LEVELS = [
    {"id": "A1", "name": "Начальный", "hint": "с нуля: слова и простые фразы"},
    {"id": "A2", "name": "Базовый", "hint": "прошедшее и будущее время, путешествия, покупки"},
    {"id": "B1", "name": "Средний", "hint": "работа, переговоры, условные предложения"},
]

# уровень | тема | пары «английский = русский»
C = """
A1|Приветствия|hello=привет; good morning=доброе утро; good evening=добрый вечер; goodbye=до свидания; thank you=спасибо; please=пожалуйста
A1|Знакомство|What is your name?=Как тебя зовут?; My name is Anna=Меня зовут Анна; Nice to meet you=Приятно познакомиться; Where are you from?=Откуда ты?; I am from Russia=Я из России; How old are you?=Сколько тебе лет?
A1|Числа от 1 до 10|one=один; two=два; three=три; four=четыре; five=пять; ten=десять
A1|Числа от 11 до 100|eleven=одиннадцать; twelve=двенадцать; fifteen=пятнадцать; twenty=двадцать; fifty=пятьдесят; one hundred=сто
A1|Цвета|red=красный; blue=синий; green=зелёный; yellow=жёлтый; black=чёрный; white=белый
A1|Семья|mother=мать; father=отец; sister=сестра; brother=брат; parents=родители; family=семья
A1|Дом|house=дом; flat=квартира; door=дверь; window=окно; floor=пол; roof=крыша
A1|Комнаты и мебель|kitchen=кухня; bedroom=спальня; bathroom=ванная; table=стол; chair=стул; bed=кровать
A1|Еда|bread=хлеб; cheese=сыр; meat=мясо; fish=рыба; rice=рис; soup=суп
A1|Напитки|water=вода; milk=молоко; tea=чай; coffee=кофе; juice=сок; a cup of tea=чашка чая
A1|Фрукты|apple=яблоко; orange=апельсин; banana=банан; pear=груша; lemon=лимон; grapes=виноград
A1|Овощи|potato=картофель; tomato=помидор; carrot=морковь; onion=лук; cabbage=капуста; cucumber=огурец
A1|Одежда|shirt=рубашка; dress=платье; jacket=куртка; shoes=туфли; trousers=брюки; hat=шляпа
A1|Тело|head=голова; hand=рука; leg=нога; eye=глаз; mouth=рот; nose=нос
A1|Животные|cat=кошка; dog=собака; horse=лошадь; cow=корова; bird=птица; mouse=мышь
A1|Погода|sun=солнце; rain=дождь; snow=снег; wind=ветер; It is cold=Холодно; It is warm=Тепло
A1|Дни недели|Monday=понедельник; Tuesday=вторник; Wednesday=среда; Thursday=четверг; Friday=пятница; Sunday=воскресенье
A1|Месяцы|January=январь; March=март; May=май; July=июль; September=сентябрь; December=декабрь
A1|Время суток|morning=утро; afternoon=день (после полудня); evening=вечер; night=ночь; today=сегодня; tomorrow=завтра
A1|Учёба|book=книга; pen=ручка; notebook=тетрадь; teacher=учитель; student=студент; lesson=урок
A1|Профессии|doctor=врач; engineer=инженер; manager=менеджер; driver=водитель; lawyer=юрист; accountant=бухгалтер
A1|Город|street=улица; shop=магазин; bank=банк; park=парк; station=вокзал; hospital=больница
A1|Транспорт|car=машина; bus=автобус; train=поезд; plane=самолёт; taxi=такси; bicycle=велосипед
A1|Глаголы движения|go=идти; come=приходить; run=бежать; walk=гулять; drive=водить машину; fly=летать
A1|Каждый день|wake up=просыпаться; get up=вставать; have breakfast=завтракать; go to work=идти на работу; cook dinner=готовить ужин; go to bed=ложиться спать
A1|Размер и форма|big=большой; small=маленький; long=длинный; short=короткий; tall=высокий; wide=широкий
A1|Чувства|happy=счастливый; sad=грустный; tired=уставший; angry=сердитый; hungry=голодный; busy=занятой
A1|Хобби|reading=чтение; music=музыка; cooking=готовка; travelling=путешествия; I like music=Мне нравится музыка; I play the guitar=Я играю на гитаре
A1|Спорт|football=футбол; tennis=теннис; swimming=плавание; running=бег; I go swimming=Я хожу плавать; We play football=Мы играем в футбол
A1|В магазине|How much is it?=Сколько это стоит?; I would like this=Я бы хотел это; Can I pay by card?=Можно оплатить картой?; It is too expensive=Это слишком дорого; cheap=дешёвый; receipt=чек
A1|Глагол to be|I am a student=Я студент; You are right=Ты прав; He is at home=Он дома; She is a doctor=Она врач; We are friends=Мы друзья; They are busy=Они заняты
A1|Have got|I have got a car=У меня есть машина; She has got a brother=У неё есть брат; Have you got a pen?=У тебя есть ручка?; We have got time=У нас есть время; He has got a cat=У него есть кошка; I have not got money=У меня нет денег
A1|There is и there are|There is a park=Здесь есть парк; There are two shops=Там два магазина; Is there a bank?=Здесь есть банк?; There is no milk=Молока нет; There are many people=Там много людей; Are there any chairs?=Есть ли стулья?
A1|Модальный глагол can|I can swim=Я умею плавать; Can you help me?=Ты можешь мне помочь?; She can speak English=Она говорит по-английски; I cannot come=Я не могу прийти; Can I come in?=Можно войти?; We can meet tomorrow=Мы можем встретиться завтра
A1|Настоящее простое время|I work in an office=Я работаю в офисе; She lives in Moscow=Она живёт в Москве; We drink coffee=Мы пьём кофе; He does not smoke=Он не курит; Do you speak English?=Ты говоришь по-английски?; Where do you live?=Где ты живёшь?
A1|Вопросительные слова|what=что; where=где; when=когда; why=почему; who=кто; how=как
A1|Предлоги места|in=в; on=на; under=под; next to=рядом с; behind=за, позади; between=между
A1|Который час|What time is it?=Который час?; It is three o'clock=Сейчас три часа; half past six=половина седьмого; a quarter to nine=без четверти девять; at noon=в полдень; in the morning=утром
A1|Вежливые фразы|Excuse me=Извините; I am sorry=Мне жаль; You are welcome=Пожалуйста (в ответ на спасибо); No problem=Без проблем; Could you repeat that?=Не могли бы вы повторить?; I do not understand=Я не понимаю
A1|Повторение уровня A1|Good morning, how are you?=Доброе утро, как дела?; I am fine, thank you=У меня всё хорошо, спасибо; I live in a big city=Я живу в большом городе; My sister is a teacher=Моя сестра учитель; I get up at seven=Я встаю в семь; See you tomorrow=До завтра
A2|Прошедшее время: правильные глаголы|I worked yesterday=Я работал вчера; She called me=Она мне позвонила; We watched a film=Мы смотрели фильм; They visited Paris=Они посетили Париж; He finished the report=Он закончил отчёт; Did you like it?=Тебе понравилось?
A2|Прошедшее время: неправильные глаголы|I went home=Я пошёл домой; She bought a car=Она купила машину; We saw the sea=Мы увидели море; He wrote a letter=Он написал письмо; I met an old friend=Я встретил старого друга; They took a taxi=Они взяли такси
A2|Путешествия|trip=поездка; ticket=билет; passport=паспорт; luggage=багаж; holiday=отпуск; I want to travel=Я хочу путешествовать
A2|В аэропорту|check-in=регистрация; boarding pass=посадочный талон; gate=выход на посадку; My flight is delayed=Мой рейс задерживается; Where is gate ten?=Где выход десять?; aisle seat=место у прохода
A2|В гостинице|I have a reservation=У меня забронирован номер; a single room=одноместный номер; Is breakfast included?=Завтрак включён?; What time is check-out?=Во сколько выезд?; The key, please=Ключ, пожалуйста; Can I leave my bags here?=Можно оставить здесь сумки?
A2|В ресторане|menu=меню; a table for two=столик на двоих; I would like the fish=Я буду рыбу; Can we have the bill?=Можно счёт?; Is service included?=Обслуживание включено?; It was delicious=Было очень вкусно
A2|Здоровье|headache=головная боль; cold=простуда; medicine=лекарство; I feel ill=Мне плохо; I have a sore throat=У меня болит горло; Get well soon=Выздоравливай скорее
A2|У врача|appointment=запись на приём; symptoms=симптомы; prescription=рецепт; How long have you felt like this?=Как давно вы так себя чувствуете?; Take two tablets a day=Принимайте по две таблетки в день; It hurts here=Здесь болит
A2|Как пройти|Turn left=Поверните налево; Turn right=Поверните направо; Go straight on=Идите прямо; It is on the corner=Это на углу; How do I get to the station?=Как пройти к вокзалу?; It is five minutes on foot=Это в пяти минутах пешком
A2|Покупки и цены|price=цена; discount=скидка; size=размер; Can I try it on?=Можно примерить?; Do you have a smaller size?=У вас есть размер поменьше?; I will take it=Я возьму это
A2|Настоящее длительное время|I am working now=Я сейчас работаю; She is reading a book=Она читает книгу; We are waiting for you=Мы ждём тебя; What are you doing?=Что ты делаешь?; It is raining=Идёт дождь; They are having lunch=Они обедают
A2|Будущее: to be going to|I am going to study=Я собираюсь учиться; We are going to buy a house=Мы собираемся купить дом; She is going to call you=Она собирается тебе позвонить; What are you going to do?=Что ты собираешься делать?; It is going to rain=Сейчас пойдёт дождь; I am not going to wait=Я не собираюсь ждать
A2|Будущее: will|I will help you=Я помогу тебе; It will be fine=Всё будет хорошо; Will you come?=Ты придёшь?; I will call you later=Я позвоню тебе позже; She will not agree=Она не согласится; We will see=Посмотрим
A2|Сравнение|bigger=больше; better=лучше; worse=хуже; the best=лучший; more expensive=дороже; This car is faster than that one=Эта машина быстрее той
A2|Характер|kind=добрый; honest=честный; lazy=ленивый; friendly=дружелюбный; shy=застенчивый; reliable=надёжный
A2|Внешность|young=молодой; old=пожилой; slim=стройный; She has long hair=У неё длинные волосы; He has blue eyes=У него голубые глаза; He is good-looking=Он симпатичный
A2|Природа|forest=лес; river=река; mountain=гора; lake=озеро; sea=море; field=поле
A2|Работа|job=работа; office=офис; colleague=коллега; salary=зарплата; boss=начальник; I work from home=Я работаю из дома
A2|Технологии|computer=компьютер; phone=телефон; password=пароль; download=скачать; The internet is not working=Интернет не работает; Send me a message=Пришли мне сообщение
A2|Телефонный разговор|Hello, this is Anna=Здравствуйте, это Анна; Can I speak to Mr Smith?=Можно поговорить с мистером Смитом?; Hold on, please=Подождите, пожалуйста; He is not available=Он сейчас недоступен; Can I leave a message?=Можно оставить сообщение?; I will call back later=Я перезвоню позже
A2|Планы на выходные|What are your plans for the weekend?=Какие у тебя планы на выходные?; I am meeting friends=Я встречаюсь с друзьями; We are going to the cinema=Мы идём в кино; I want to relax=Я хочу отдохнуть; Are you free on Saturday?=Ты свободен в субботу?; Let us go out=Давай куда-нибудь сходим
A2|Приглашения|Would you like to come?=Не хотите прийти?; I would love to=С удовольствием; Sorry, I cannot=Извините, не могу; Maybe next time=Может, в следующий раз; Thanks for inviting me=Спасибо за приглашение; What time should I come?=Во сколько мне прийти?
A2|Советы: should|You should rest=Тебе стоит отдохнуть; You should not worry=Не стоит волноваться; What should I do?=Что мне делать?; You should see a doctor=Тебе стоит сходить к врачу; We should leave now=Нам пора уходить; Should I call him?=Мне ему позвонить?
A2|Обязанность: must и have to|I must go=Я должен идти; You must not be late=Нельзя опаздывать; I have to work on Saturday=Мне приходится работать в субботу; Do I have to pay?=Мне нужно платить?; You do not have to come=Тебе не обязательно приходить; She has to get up early=Ей приходится рано вставать
A2|Настоящее совершенное время|I have finished=Я закончил; Have you ever been to London?=Ты когда-нибудь был в Лондоне?; She has just left=Она только что ушла; I have never seen it=Я никогда этого не видел; We have lived here for five years=Мы живём здесь пять лет; Has he called yet?=Он уже позвонил?
A2|Как часто|always=всегда; usually=обычно; often=часто; sometimes=иногда; rarely=редко; never=никогда
A2|Эмоции|I am so glad=Я так рад; That is great news=Это отличная новость; I am worried=Я волнуюсь; Do not be upset=Не расстраивайся; I am surprised=Я удивлён; What a pity=Как жаль
A2|Кино и музыка|film=фильм; actor=актёр; song=песня; concert=концерт; What kind of music do you like?=Какую музыку ты любишь?; The film was boring=Фильм был скучным
A2|Праздники|birthday=день рождения; present=подарок; Happy birthday=С днём рождения; Merry Christmas=Счастливого Рождества; Happy New Year=С Новым годом; Congratulations=Поздравляю
A2|Повторение уровня A2|Last year I went to Spain=В прошлом году я ездил в Испанию; I have never tried it=Я никогда это не пробовал; I am going to learn to drive=Я собираюсь научиться водить; You should try it=Тебе стоит попробовать; It is cheaper than the other one=Это дешевле, чем другое; I will let you know=Я дам тебе знать
B1|Собеседование|Tell me about yourself=Расскажите о себе; What are your strengths?=Какие у вас сильные стороны?; I have three years of experience=У меня три года опыта; Why do you want this job?=Почему вы хотите эту работу?; I am a team player=Я умею работать в команде; When can you start?=Когда вы можете приступить?
B1|В офисе|deadline=срок; meeting room=переговорная; printer=принтер; I am on a call=Я на созвоне; Could you send me the file?=Не могли бы вы прислать мне файл?; I will be out of the office tomorrow=Завтра меня не будет в офисе
B1|Совещание|agenda=повестка; Let us get started=Давайте начнём; Any questions?=Есть вопросы?; I would like to add something=Я бы хотел кое-что добавить; Let us move on=Давайте двигаться дальше; To sum up=Подводя итог
B1|Деловая переписка|Dear Mr Brown=Уважаемый мистер Браун; I am writing to ask about=Пишу, чтобы узнать о; Please find attached=Во вложении; I look forward to hearing from you=Жду вашего ответа; Best regards=С уважением; Thank you for your quick reply=Спасибо за быстрый ответ
B1|Презентация|Today I am going to talk about=Сегодня я расскажу о; Let me start with=Позвольте начать с; As you can see on this slide=Как видно на этом слайде; This brings me to my next point=Это подводит меня к следующему пункту; Thank you for your attention=Спасибо за внимание; Are there any questions?=Есть ли вопросы?
B1|Мнение|In my opinion=По моему мнению; I think that=Я думаю, что; As far as I know=Насколько я знаю; It seems to me that=Мне кажется, что; I am not sure about that=Я в этом не уверен; From my point of view=С моей точки зрения
B1|Согласие и несогласие|I totally agree=Полностью согласен; That is a good point=Это хорошее замечание; I see what you mean=Я понимаю, что вы имеете в виду; I am afraid I disagree=Боюсь, я не согласен; That is not quite right=Это не совсем так; Let us find a compromise=Давайте найдём компромисс
B1|Вежливые просьбы|Could you help me with this?=Не могли бы вы помочь мне с этим?; Would you mind closing the window?=Вы не против закрыть окно?; Is it possible to change the date?=Можно ли изменить дату?; I was wondering if you could help=Я хотел спросить, не могли бы вы помочь; Do you think you could call me back?=Как вы думаете, вы могли бы перезвонить?; I would appreciate your help=Я был бы признателен за помощь
B1|Жалобы|I would like to make a complaint=Я хочу подать жалобу; There is a problem with my order=С моим заказом проблема; It does not work=Это не работает; I would like a refund=Я хочу вернуть деньги; This is not what I ordered=Это не то, что я заказывал; Could you fix it as soon as possible?=Не могли бы вы исправить это как можно скорее?
B1|Переговоры|offer=предложение; terms=условия; contract=договор; We can offer a discount=Мы можем предложить скидку; That price is too high for us=Эта цена для нас слишком высокая; Let us discuss the details=Давайте обсудим детали
B1|Условные предложения: реальное условие|If it rains, we will stay at home=Если пойдёт дождь, мы останемся дома; If you hurry, you will catch the train=Если поспешишь, успеешь на поезд; If I have time, I will call you=Если будет время, я позвоню; What will you do if he says no?=Что ты сделаешь, если он откажет?; If you heat ice, it melts=Если нагреть лёд, он тает; Unless you study, you will fail=Если не будешь учиться, провалишься
B1|Условные предложения: нереальное условие|If I were you, I would accept=На твоём месте я бы согласился; If I had more time, I would travel=Если бы у меня было больше времени, я бы путешествовал; What would you do if you won?=Что бы ты сделал, если бы выиграл?; If I knew, I would tell you=Если бы я знал, я бы сказал; I would buy it if it were cheaper=Я бы купил, если бы было дешевле; If only I could help=Если бы только я мог помочь
B1|Страдательный залог|The report was written yesterday=Отчёт написали вчера; English is spoken here=Здесь говорят по-английски; The office is cleaned every day=Офис убирают каждый день; The meeting has been cancelled=Встречу отменили; The car is being repaired=Машину ремонтируют; It was made in Italy=Это сделано в Италии
B1|Косвенная речь|He said that he was tired=Он сказал, что устал; She told me she would come=Она сказала мне, что придёт; They asked where I lived=Они спросили, где я живу; He asked if I was ready=Он спросил, готов ли я; She said she had finished=Она сказала, что закончила; I told him to wait=Я сказал ему подождать
B1|Фразовые глаголы: часть 1|give up=бросить, сдаться; look for=искать; find out=выяснить; turn on=включить; turn off=выключить; put off=откладывать
B1|Фразовые глаголы: часть 2|carry on=продолжать; set up=организовать, настроить; run out of=закончиться (о запасах); get on with=ладить с; look forward to=ждать с нетерпением; come up with=придумать
B1|Устойчивые выражения|It is a piece of cake=Это проще простого; Break a leg=Ни пуха ни пера; It is not my cup of tea=Это не моё; Better late than never=Лучше поздно, чем никогда; Time is money=Время — деньги; Let us call it a day=На сегодня хватит
B1|Связки|however=однако; therefore=поэтому; although=хотя; moreover=более того; for example=например; as a result=в результате
B1|Учёба и экзамены|exam=экзамен; degree=учёная степень, диплом; I passed the exam=Я сдал экзамен; I failed the test=Я не сдал тест; I am preparing for an interview=Я готовлюсь к собеседованию; I need more practice=Мне нужно больше практики
B1|Экология|environment=окружающая среда; pollution=загрязнение; climate change=изменение климата; recycling=переработка отходов; We should save energy=Нам стоит экономить энергию; renewable energy=возобновляемая энергия
B1|Новости|news=новости; article=статья; According to the report=Согласно отчёту; It has been announced that=Было объявлено, что; prices have risen=цены выросли; The situation is getting better=Ситуация улучшается
B1|Деньги и банк|account=счёт в банке; loan=кредит; transfer=перевод; I would like to open an account=Я хотел бы открыть счёт; What is the exchange rate?=Какой курс обмена?; My card has been blocked=Моя карта заблокирована
B1|Проблемы в поездке|I have lost my passport=Я потерял паспорт; My luggage has not arrived=Мой багаж не прибыл; I missed my flight=Я опоздал на рейс; The train was cancelled=Поезд отменили; Where is the nearest police station?=Где ближайший полицейский участок?; I need help=Мне нужна помощь
B1|Светская беседа|How was your weekend?=Как прошли выходные?; Have you been busy lately?=Ты в последнее время был занят?; What do you do for a living?=Чем вы занимаетесь?; It is nice weather today=Сегодня хорошая погода; How is your family?=Как твоя семья?; It was nice talking to you=Было приятно поговорить
B1|Рабочие звонки|I am calling about the order=Я звоню по поводу заказа; Could you speak a bit slower?=Не могли бы вы говорить чуть медленнее?; Sorry, the line is bad=Извините, плохая связь; Let me check and call you back=Я проверю и перезвоню; Could you spell that, please?=Не могли бы вы продиктовать по буквам?; Thank you for calling=Спасибо за звонок
B1|Время и сроки|on time=вовремя; in advance=заранее; as soon as possible=как можно скорее; We are behind schedule=Мы отстаём от графика; The deadline is next Friday=Срок — в следующую пятницу; Can we postpone the meeting?=Можно перенести встречу?
B1|Решение проблем|What seems to be the problem?=В чём проблема?; Let us look at the options=Давайте рассмотрим варианты; We need to find a solution=Нам нужно найти решение; What do you suggest?=Что вы предлагаете?; It is worth trying=Стоит попробовать; That should solve the problem=Это должно решить проблему
B1|Обратная связь|Well done=Отличная работа; You did a great job=Вы отлично справились; There is room for improvement=Есть что улучшить; Could you explain your decision?=Не могли бы вы объяснить своё решение?; Thank you for the feedback=Спасибо за обратную связь; I will take that into account=Я это учту
B1|Карьера|promotion=повышение; career=карьера; skills=навыки; I would like to develop my skills=Я хотел бы развивать навыки; I am looking for a new job=Я ищу новую работу; I am responsible for sales=Я отвечаю за продажи
B1|Итоговое повторение|If I had known, I would have come=Если бы я знал, я бы пришёл; I have been working here for two years=Я работаю здесь два года; The project was finished on time=Проект закончили вовремя; Could you tell me where the office is?=Не подскажете, где офис?; I am looking forward to working with you=С нетерпением жду совместной работы; Thank you for everything=Спасибо за всё
"""

# трудные для русскоговорящих звуки — по написанию и транскрипции
def sounds(en, ipa):
    s, low = [], en.lower()
    if "θ" in ipa: s.append("th")
    if "ð" in ipa: s.append("dh")
    if re.search(r"(^|\s)w|wh", low) and "w" in ipa: s.append("w")
    if re.search(r"(^|\s)h", low) and "h" in ipa: s.append("h")
    if "r" in ipa: s.append("r")
    if "æ" in ipa: s.append("ae")
    if "ŋ" in ipa: s.append("ng")
    if "iː" in ipa: s.append("ii")
    return s[:3]


FIX = {"one": "wʌn", "a": "ə", "an": "ən"}              # где espeak даёт неудачный вариант
ONSET = {"pr", "br", "tr", "dr", "kr", "ɡr", "fr", "θr", "ʃr", "pl", "bl", "kl", "ɡl", "fl", "sl", "sp", "st", "sk", "sm", "sn",
         "sw", "tw", "kw", "dj", "tj", "nj", "pj", "bj", "kj", "mj", "fj", "vj", "hj", "lj"}
CONS = "bcdfghjklmnpqrstvwxzʃʒθðŋɡ"


def ipa_word(ph, w):
    if w.lower() in FIX:
        return FIX[w.lower()]
    r = "".join("".join(x) for x in ph.phonemize("en-gb-x-rp", w)).strip(" .?!,")
    r = r.replace("ɹ", "r").replace("ɐ", "ə").replace("ᵻ", "ɪ").replace("ˌ", "").replace("ɛ", "e")
    if r.count("ˈ") and len(re.findall(r"[aeiouæɑɒɔəɜɪʊʌ]+ː?", r)) <= 1:
        return r.replace("ˈ", "")                                # односложные — без ударения
    i = r.find("ˈ")
    if i > 0:                                                    # ударение ставим перед слогом, как в словарях
        j = i
        while j > 0 and r[j - 1] in CONS:
            j -= 1
        cl = r[j:i]
        take = 2 if len(cl) >= 2 and cl[-2:] in ONSET else (1 if cl else 0)
        if len(cl) >= 3 and cl[-3:-2] == "s" and cl[-2:] in ONSET:
            take = 3
        if cl[-2:] in ("dʒ", "tʃ"):
            take = 2                                             # dʒ и tʃ — один звук
        if j == 0:
            take = len(cl)                                       # начало слова: «ˈpr…»
        r = r[:i - take] + "ˈ" + r[i - take:i] + r[i + 1:]
    return r


def main():
    from piper_tts.phonemize_espeak import EspeakPhonemizer
    ph = EspeakPhonemizer()
    lessons = []
    for n, line in enumerate(x for x in C.strip().splitlines() if x.strip()):
        lvl, title, body = line.split("|")
        items = []
        for pair in body.split(";"):
            en, ru = [p.strip() for p in pair.split("=", 1)]
            words = re.findall(r"[A-Za-z']+(?:-[A-Za-z]+)?", en)
            ipa = " ".join(ipa_word(ph, w) for w in words)
            it = {"en": en, "ru": ru, "ipa": ipa}
            snd = sounds(en, ipa)
            if snd:
                it["snd"] = snd
            items.append(it)
        assert len(items) == 6, (title, len(items))
        lessons.append({"n": n + 1, "level": lvl, "title": title, "items": items})
    assert len(lessons) == 100, len(lessons)
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site", "lessons.js")
    with open(out, "w", encoding="utf-8") as f:
        f.write("/* Сгенерировано build/curriculum.py — правьте программу там. */\n")
        f.write("window.LEVELS = " + json.dumps(LEVELS, ensure_ascii=False) + ";\n")
        f.write("window.LESSONS = " + json.dumps(lessons, ensure_ascii=False, indent=0) + ";\n")
        f.write(SOUNDS_JS)
    from collections import Counter
    print("уроков:", len(lessons), Counter(l["level"] for l in lessons))


SOUNDS_JS = """window.SOUNDS = {
  th: 'Звук TH — это не «с» и не «ф». Кончик языка чуть-чуть между зубами, мягкий выдох.',
  dh: 'Звонкий TH — кончик языка между зубами, но со звуком голоса. Не «з» и не «д».',
  w: 'Звук W — губы трубочкой, как для «у», и сразу раскрыть. Не «в».',
  h: 'Английский H — лёгкий выдох, мягче русского «х».',
  r: 'Английский R — язык не вибрирует, кончик загнут назад и ничего не касается.',
  ae: 'Звук [æ] — между «а» и «э»: рот широко открыт, как для «а», а звучит «э».',
  ng: 'NG — носовой звук, «г» на конце не произносится.',
  ii: 'Долгое [iː] — тяните «и» дольше обычного.',
};
"""

if __name__ == "__main__":
    main()
