# Switch
The switcher of the text on MacOS



# Functionality

1. Person enters the text
2. The program detects how to change it
3. If the program detected the language incorrectly (f.e. the text is partly in english and partly in russian, and program detects the direction en-to-ru, while user wanted ru-to-en), the user may switch the direction with a button, and system automatically converts the text into another one. 



# Notes

1. The system does not consider signs, such as ,. during the translation from English to Russian; so, if you wanted to write ```Ghbdtn, rfr ltkf? ``` as ```Привет, как дела?```, you will get ```Приветб как дела?```. Consider this fact
2. The system does not consider words that are written in both languges simultaneously (f.e. ```ghbвет```)
