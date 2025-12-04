define d = Character("Дилан(ты)", color="#7d9cac")
define n = Character("Нил", color="#aea7a1")
define b = Character("Баки", color="#758e75")
define k = Character("Кит", color="#bb9ba6")
define t = Character("учитель", color="bb9ba6")

image classroom = "classroom.png"
image corridor = "corridor.png"

image Baki = 'Baki/Baki.png'
image BakiDis = 'Baki/BakiDis.png'
image BakiDisspeaks = 'Baki/BakiDisspeaks.png'
image BakiSpeaks = 'Baki/BakiSpeaks.png'
image BakiSmile = 'Baki/BakiSmile.png'
image Bakiback = 'Baki/Bakiback.png'

image Kit = 'Kit/Kit.png'
image KitSpeaks = 'Kit/KitSpeaks.png'
image KitSmile = 'Kit/KitSmile.png'
image KitSmilespeaks = 'Kit/KitSmilespeaks.png'
image Kitback = 'Kit/Kitback.png'


define sys = Character(None, what_color="#FFFFFF", window_background="#000000a0") 

transform right_small:
    zoom 0.6
    xalign 0.5
    yalign 0.8

transform left_small:
    zoom 0.6
    xalign 0.11
    yalign 0.8

label start:

    scene classroom

    show Bakiback at right_small
    show Kitback at left_small

    "Это был последний урок."
    show Bakiback
    with dissolve

    show Kitback
    with dissolve
    "Это был последний урок."
    "В кабинете математики стояла почти полная тишина. За окнами медленно темнело."
    "Но стоило учительнице выйти на пару минут, в классе сразу поднялся шум — стулья заскрипели, ребята заговорили, тетради захлопнулись."
    "Именно в этот момент Кит решил заговорить."
    hide Kitback
    show KitSmilespeaks at left_small
    with dissolve
    k "Эй, вы слышали хоть раз эту историю про старую программу в нашей школе? Говорят, ей уже лет двадцать, и она до сих пор где-то работает!"
    hide KitSmilespeaks
    show Kit at left_small
    hide Bakiback
    show BakiDisspeaks at right_small
    b "Ты опять? Вчера у тебя дух с физры по коридору бегал."
    hide Kit
    show KitSpeaks at left_small
    hide BakiDisspeaks
    show Baki at right_small
    k "Не-не-не, это реально! Я слышал от других классов. Тут когда-то была экспериментальная программа — что-то вроде «умного ассистента» для уроков."
    hide KitSpeaks
    show Kit at left_small
    n "И что, она следила за действиями ученика? Звучит… очень технически и очень странно."
    hide Kit
    show KitSmilespeaks at left_small
    k "Вот! А вы говорите «дух с физры»."
    hide KitSmilespeaks
    show KitSmile at left_small

    menu:
        "И вы реально верите в это?":
            hide KitSmile
            show KitSpeaks at left_small
            k "Так это реально! Можем даже сегодня проверить"
        "И где она сейчас?":
            hide Baki
            show BakiSpeaks at right_small
            b "Компьютер с этой программой закрыли в старом кабинете информатики. Ключ забрали, потом сам кабинет перестали использовать. И вот что странно — программу никто не смог удалить."
            hide BakiSpeaks
            show Baki at right_small
            n "Самосохраняющийся код? Это… впечатляет. Особенно для начала двухтысячных."
    hide KitSmile
    show KitSmilespeaks at left_small
    k "А ещё говорят, что иногда тот компьютер включался сам. Без кнопки, без сети."
    hide KitSmilespeaks
    show Kit at left_small
    hide Baki
    show BakiSpeaks at right_small
    b "Ага. Если верить школьным страшилкам. Но факт: кабинет так и закрыт. Никто туда давно не заходил."
    hide BakiSpeaks
    show BakiDis at right_small
    hide Kit
    show KitSmilespeaks at left_small
    k "Так может… проверим? Сегодня вечером? Чё нам, слабо?"
    hide KitSmilespeaks
    show Kit at left_small
    "Дверь класса резко открывается."
    hide BakiDis
    show Bakiback at right_small
    hide Kit
    show Kitback at left_small
    with dissolve
    t "Так. Что-то вы расшумелись."

    "Все мгновенно замолкают. Кто-то делает вид, что пишет."
    hide Kitback
    show KitSmilespeaks at left_small
    k "А ещe..."

    t "Кит!"
    hide KitSmilespeaks
    show Kitback at left_small
    k "Всё-всё."
    t "Заканчиваем работу. Собираем тетради и сдаем."


play sound "bell.mp3"

"Раздаётся звонок."

"Ученики сразу начинают собираться: закрывают тетради, кладут ручки в пеналы, задвигают стулья."

"В классе становится шумнее — всё как обычно после конца занятия."

define sys = Character(None, what_color="#FFFFFF", window_background="#000000a0") 

label start2:
    scene corridor

"..."


default number = 0
default moves = 0
default logic_win = False

label logic_game:
    $ number = 0
    $ moves = 0
    $ logic_win = False

    scene black
    d "Нужно получить число 7."

    call screen logic_puzzle

    if logic_win:
        d "Система приняла код."
        call screen search_screen
    else:
        d "Я провалился..."

    return
screen logic_puzzle():
    tag game

    # фон
    add "logicgame.png"

    frame:
        xpos 200
        ypos 120
        padding (25, 25)

        vbox:
            spacing 20

            text "Логическая система" size 40
            text "Текущее число: [number]" size 32
            text "Ходов: [moves] / 5" size 24

            hbox:
                spacing 30

                textbutton "+1":
                    action [
                        SetVariable("number", number + 1),
                        SetVariable("moves", moves + 1)
                    ]

                textbutton "×2":
                    action [
                        SetVariable("number", number * 2),
                        SetVariable("moves", moves + 1)
                    ]

                textbutton "-1":
                    action If(
                        number > 0,
                        [
                            SetVariable("number", number - 1),
                            SetVariable("moves", moves + 1)
                        ],
                        NullAction()
                    )

            if number == 7:
                text "ДОСТУП РАЗРЕШЁН" size 36 color "#00ff99"
                textbutton "Продолжить":
                    action [
                        SetVariable("logic_win", True),
                        Return()
                    ]

            if moves >= 5 and number != 7:
                text "ДОСТУП ОТКЛОНЁН" size 36 color "#ff6666"
                textbutton "Выйти":
                    action Return()


    # Экран поиска ключа
screen search_screen():
    tag game

    # Фон с комнатой
    add "loicgame.png"
    $ item_message = ""

    # Текстовое сообщение
    if item_message != "":
        frame:
            xalign 0.5
            yalign 0.85
            padding (20, 10)
            text item_message size 28

    # Кофе (не то)
    imagebutton:
        xpos 150
        ypos 420
        idle "coffee.png"
        hover "coffee_hover.png"
        action SetVariable("item_message", "Это не то.")

    # Сумка (не то)
    imagebutton:
        xpos 800
        ypos 380
        idle "bag.png"
        hover "bag_hover.png"
        action SetVariable("item_message", "Здесь ничего нет.")

    # Ключ (правильный)
    imagebutton:
        xpos 520
        ypos 500
        idle "key.png"
        hover "key_hover.png"
        action [
            SetVariable("item_message", "Ключ найден."),
            SetVariable("key_found", True),
            Return()
        ]

    # Кнопка выйти (по желанию)
    textbutton "Выйти":
        xalign 0.95
        yalign 0.05
        action Return()