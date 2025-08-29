import asyncio
import os

from controllers.pw_program_check_controller import PWCheckController
from data_classes.group import Group
from util import choice_menu


LOCAL = True  # not use parallelism
PC_NAMES = {f'27-{x}' for x in range(1, 14)} - {'27-7'} | {'L-22', 'L-29', 'K27'}


controller = PWCheckController()


controller.run()


# # Меню групп
# groups_dir = 'groups-2324'
# group_files = os.listdir(groups_dir)
# chousen_group_names = choice_menu(group_files, 'Выбор групп: ')
#
# groups = []
#
# for group_name in chousen_group_names:
#     with open(f'{groups_dir}\\{group_name}', encoding='utf-8') as group_file:
#         year, litera, *other = group_file.readline().split()
#         number = other.pop() if len(other) == 1 else ''
#         students = sorted(student.replace('\n', '') for student in group_file.readlines())
#         groups.append(Group(year, litera, number, students))
#
# # Меню ПР
#
# group_files = os.listdir(groups_dir)
# chousen_group_names = choice_menu(group_files, 'Выбор групп: ')