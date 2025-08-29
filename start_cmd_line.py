import json

from task_solution import PWSolutions
from menu import print_menu, PWSMenu, StudentsMenu


HELP = 'HELP!!!'


menu = None
all_pws = json.load(open('json_repository/pws_22_23.json', encoding='utf-8'))
all_tests = json.load(open('json_repository/pw_tests_22_23.json', encoding='utf-8'))
all_groups = json.load(open('json_repository/students_22_23.json', encoding='utf-8'))
solutions = PWSolutions(all_groups)


while (cmd := input('>> ')) not in ['exit', ' ']:

    match cmd:
        case 'help':
            print(HELP)
        case 'pws':
            menu = PWSMenu(all_pws, solutions.search)
            print_menu(menu.items_for_print(), 'Практические работы:')
        case 'stds':
            menu = StudentsMenu(solutions.students(), solutions.search)
            print_menu(menu.items_for_print(), 'Выберите учеников для проверки:')

        # case number if number.isnumeric():
        #     menu.choice(int(number))
        case numbers if all(n.isnumeric() for n in numbers.split()):
            menu.choice([int(n) for n in numbers.split()])
