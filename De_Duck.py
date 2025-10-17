#Imports 
from tkinter import Tk
from tkinter.filedialog import askopenfilename
from openai import OpenAI
from backend import *






def art():
    de_duck = r"""
    █████   █████          █████    ██   ██   ████   ██    ██
    ██  ██  ██             ██  ██   ██   ██  ██   █  ██   ██
    ██  ██  ██             ██  ██   ██   ██  ██      ██  ██
    ██  ██  ████    █████  ██  ██   ██   ██  ██      ████
    ██  ██  ██             ██  ██   ██   ██  ██      ██  ██
    ██  ██  ██             ██  ██   ██   ██  ██   █  ██   ██
    █████   █████          █████     █████    ████   ██    ██
    """

    print(de_duck)
    print('v.1')


def disclaimer():
    disclaimer_text = """
    DISCLAIMER: This tool is intended for educational purposes only. 
    Unauthorized access to computer systems is illegal and unethical. 
    Always obtain explicit permission before conducting any security assessments.
    The author is not responsible for any misuse of this tool.
    """
    print(disclaimer_text)

def menu():
    menu_options = """
1)Help
2)Credits
3)Exit
"""
    print(menu_options)

    while True:
        try:
            choice = int(input('Please Enter Your Choice Here: '))
            if choice>3:
                raise ValueError
            elif choice<1:
                raise ValueError
            else:
                break
        except ValueError:
            print('Please Enter a Valid Input ')



    if choice == 1:
        de_duck_help()
    elif choice == 2:
            credits()
    else:
        exit

def de_duck_help():
    import_help_text = "\033[91m" + 'Import De-Duck' + "\033[0m"
    import_help_title = "\033[95m" + "Import De-duck" + "\033[0m"
    function_help_call = "\033[91m" + "de_duck()" + "\033[0m"
    start = "\033[91m" + "Start" + "\033[0m"
    Help_start =f"""

-----------------
HOW TO USE DE-DUCK
------------------

\n {import_help_title}

\nTo Use De-duck you must first import it at the start of your code, this can be done by typing the following code ---> {import_help_text}
After That you then need to call a function at the end of your code so that it can be used, please call the function ---> {function_help_call}
And Finnaly to start this tool properly, you will need to navigate to the menu and select the {start} Feature in the menu which will then allow
the program to go through your code and explain the error's you get to you.

Thank You for Using De-Duck


"""
    print(Help_start)

    while True:
        try:
            go_back = input('Would You like to return back to the menu? (y/n): ').strip().lower()
            if go_back not in ["y","n"]:
                raise ValueError
            else:
                break
        except ValueError:
            print('Please input ethier y or n')

        if go_back == 'y':
            menu()
        else:
            exit

    if go_back == 'y':
        menu()
    else:
        exit

def credits():
    text1 = "\t\nDeveloped By"
    text2 = "\tAlexandru Dima"
    text3 ="\t2025"
    orange_text1 = "\033[38;2;255;165;0m" + text1 + "\033[0m"
    yellow_text2 = "\033[93m" + text2 + "\033[0m"
    orange_text3 = "\033[38;2;255;165;0m" + text3 + "\033[0m"
    print(orange_text1)
    print(yellow_text2)
    print(orange_text3)

    while True:
        try:
            go_back = input('\nWould You like to return back to the menu? (y/n): ').strip().lower()
            if go_back not in ["y","n"]:
                raise ValueError
            else:
                break
        except ValueError:
            print('Please input ethier y or n')

    if go_back == 'y':
        menu()
    else:
        exit

#===================================================================================================================================================================================



def de_duck():
    art()
    disclaimer()
    run_file_and_ai_explain()
    menu()

de_duck()

