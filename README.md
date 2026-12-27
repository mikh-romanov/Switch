# Switch
The switcher of the text on MacOS



# Functionality

1. Press Option: the last typed word is converted to the other layout
2. Press Option again: the original word is restored
3. Select text and press Option: the selection is converted



# Notes

1. The system does not consider signs, such as ,. during the translation from English to Russian; so, if you wanted to write ```Ghbdtn, rfr ltkf? ``` as ```Привет, как дела?```, you will get ```Приветб как дела?```. Consider this fact
2. The system does not consider words that are written in both languges simultaneously (f.e. ```ghbвет```)


# Plan (in russian)

План проекта Switch

Цель: нажал Option, и последнее слово или выделенный текст перевелись в другую раскладку. Нажал ещё раз, и всё вернулось.

Этап	Что сделать	Файл	Готово, когда

1. Поймать короткое нажатие Option	hotkey.py	Печатает «Option» на короткое нажатие, молчит на Option+стрелку и клик
2.	Запоминать последнее слово	hotkey.py	После ghbdtn и Option печатает ghbdtn. Клик и стрелки очищают слово
3.	Заменить слово: стереть и напечатать новое	replacer.py	ghbdtn превращается в привет прямо в Заметках
4.	Вернуть по второму нажатию	replacer.py	Второй Option возвращает ghbdtn
5. 	Переключать раскладку вместе с текстом	layout.py	Следующее слово сразу печатается на нужном языке
6.	Перевести выделенное через буфер обмена	replacer.py	Выделенный текст меняется, старый буфер на месте
7.	Иконка в строке меню или в панеле инструментов: пауза и выход	app.py	Работает без вывода в Терминал
8.	Собрать .app и добавить в автозапуск	setup.py	Запускается двойным кликом