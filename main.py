import os
import shutil
import time
from colored_text import good_or_bad, good_normal_or_bad
from concurrent.futures import ThreadPoolExecutor
from instruction import Instruction
from itertools import product
from functools import partial
from task_solution import PythonTaskSolution, PascalTaskSolution
from util import choice_menu


def find_group_work_dirs(pc, year, group_name):
    """ Проверка существования папки класса/группы на ПК """
    path = os.path.join(f'\\\\{pc}', 'd', f'{year} классы', group_name)
    if os.path.exists(path):
        return pc, path


def find_solution(solution_name, pw_path, task_name, task_filename, group, theme, pw_name):
    """ Если находит файл с кодом, создаёт объект решения. """
    std_pw_dir = f'{group}_{solution_name}_{pw_name}'
    if theme == 'Pascal':
        LangTaskSolution = PascalTaskSolution
        extension = 'pas'
    else:
        LangTaskSolution = PythonTaskSolution
        extension = 'py'

    full_code_filename = os.path.join(pw_path, f'{task_filename}.{extension}')
    copy_code_filename = os.path.join(
        CASH_DIR, std_pw_dir, f'{task_filename}.{extension}'
    )
    if os.path.exists(full_code_filename):
        path = os.path.join(CASH_DIR, std_pw_dir)
        if not os.path.exists(path):
            os.mkdir(path)
        shutil.copy2(full_code_filename, copy_code_filename)
        return LangTaskSolution(solution_name, pw_name, task_name, copy_code_filename)


USE_THREADS = True
LOCAL = False

pc_names = {f'27-{x}' for x in range(1, 15)} | {f'L-{x}' for x in range(17, 30)} | {'K27'}


# Подготовка папки кэша
# if not LOCAL:
CASH_DIR = r'd:\cash_pwc'
if os.path.exists(CASH_DIR):
    shutil.rmtree(CASH_DIR)
os.mkdir(CASH_DIR)


# Меню групп
group_files = os.listdir('groups')
group_names = choice_menu(group_files, 'Выбор групп: ')
groups_for_check = []
for group in group_names:
    parts = group.split('-')
    group_attr = (parts[0][:-1], parts[0][-1])
    if len(parts) == 2:
        group_attr = group_attr + (parts[1], )
    groups_for_check.append(group_attr)

# Меню ПР
pw_names = os.listdir('pws')
pws_for_check = choice_menu(pw_names, 'Выбор практических работ: ')

# Проверка
for group_attr, pw_name in zip(groups_for_check, pws_for_check):
    # прочитать файл инструкций
    instruct_filename = os.path.join('pws', pw_name)
    instruction = Instruction(instruct_filename, *group_attr)

    # прочитать список группы
    with open(f'groups\\{instruction.group()}', encoding='utf-8') as group_list:
        group = [x for x in group_list.read().splitlines()][1:]

    # найти рабочие папки класса
    group_work_dirs = None
    if LOCAL:
        group_work_dirs = [('local', os.path.join(r'd:\Файлы учеников\2024-05-15', instruction.group()))]
    else:
        start = time.time()

        fgwd = partial(
            find_group_work_dirs,
            year=instruction.year,
            group_name=instruction.classname()
        )
        if USE_THREADS:
            with ThreadPoolExecutor(max_workers=16) as tpe:
                # amount_pc = len(pc_names)
                results = tpe.map(fgwd, pc_names)
        else:
            results = map(fgwd, pc_names)
        group_work_dirs = [work_dir for work_dir in results if work_dir is not None]

        end = time.time() - start
        print('T - поиск папок класса:', end)


    # найти папки учеников, выполнявших работу
    start = time.time()

    students_works = {}

    for student in group:
        for pc_name, work_dir in group_work_dirs:
            for dir_name in os.listdir(work_dir):
                student_path = os.path.join(work_dir, dir_name)
                pw_path = os.path.join(student_path, instruction.theme, instruction.pw_name)
                contains_lastname = dir_name.lower().find(student.lower()) >= 0
                if contains_lastname and os.path.isdir(student_path) and os.path.exists(pw_path):
                    key = f'{student} ({pc_name})'
                    students_works[key] = {}
                    students_works[key]['pw_path'] = pw_path
                    students_works[key]['std_name'] = student

    end = time.time() - start
    print('T - поиск папок практической работы:', end)


    print('Работа не найдена:')
    has_not_pw_dir = set(group) - set(students_works[key]['std_name'] for key in students_works.keys())
    for std in sorted(has_not_pw_dir):
        print(std)
    print('-'*10)

    # Найти файлы работы
    start = time.time()

    solutions = []

    fs = partial(
        find_solution,
        group=instruction.group(),
        theme=instruction.theme,
        pw_name=instruction.pw_name
    )

    data_for_find_solutions = [[], [], [], []]
    for task_name, std_work in product(instruction.tasks, students_works):
        data_for_find_solutions[0].append(std_work)
        data_for_find_solutions[1].append(students_works[std_work]['pw_path'])
        data_for_find_solutions[2].append(task_name)
        data_for_find_solutions[3].append(instruction.tasks[task_name]['filename'])

    if USE_THREADS:
        with ThreadPoolExecutor(max_workers=16) as tpe:
            results = tpe.map(fs, *data_for_find_solutions)
    else:
        results = map(fs, *data_for_find_solutions)
    solutions = [solution for solution in results if solution is not None]

    end = time.time() - start
    print('T - поиск и копирование решений:', end)


    std_with_sols = sorted(set(x.student for x in solutions))
    print('Найдены решения:')
    std_for_tests = choice_menu(std_with_sols, 'Укажите цель проверки: ')



    # print('0 - Выбрать все')
    # for i in range(len(std_with_sols)):
    #     print(f'{i + 1}) {std_with_sols[i]}')

    print('-'*10)

    # targets = input('Укажите цель проверки: ')
    # std_for_tests = std_with_sols if targets == '0' else sorted(std_with_sols[int(x)-1] for x in targets.split())


    start = time.time()

    # Запустить тесты для каждого решения
    if USE_THREADS:
        solutions_for_run = []
        tests_for_run = []
        for sol in solutions:
            if sol.student in std_for_tests:
                solutions_for_run.append(sol)
                tests_for_run.append(instruction.tasks[sol.task_name]['tests'])
        with ThreadPoolExecutor(max_workers=16) as tpe:
            futures_runs = tpe.map(lambda s, t: s.run_tests(t), solutions_for_run, tests_for_run)
            for future in futures_runs:
                pass
    else:
        # Здесь вставляются тесты!
        for_run = [(s, instruction.tasks[s.task_name]['tests']) for s in solutions if s.student in std_for_tests]
        for s, t in for_run:
            s.run_tests(t)

    end = time.time() - start
    print('T - тестирование программ:', end)

    if all(s.is_tested for s in solutions if s.student in std_for_tests):
        print('all solutions for runs is tested')

    report_type = choice_menu(['Краткий', 'Средний', 'Полный'], 'Выберите тип отчёта: ')[0]

    for std in std_for_tests:
        print('-' * 10)
        std_sols = [s for s in solutions if s.student == std]
        print(good_normal_or_bad(all(s.solution_success for s in std_sols), std.upper()))
        for sol in std_sols:
            if report_type == 'Краткий':
                report = sol.short_report()
            elif report_type == 'Средний':
                report = sol.mid_report()
            else:
                report = sol.full_report()
            print(*report, sep='\n')
    print('=' * 10)
