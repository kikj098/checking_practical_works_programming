from typing import Tuple, List
from pwc_models.group_components import *
from pwc_models.solutions import *


class PWCModel:
    def __init__(self, init_repository, report_repository, solution_file_manager):
        # Сборка исходного состояния модели
        self.solutions = SolutionManager(solution_file_manager)
        self.groups = [Group(**group) for group in init_repository.groups()]
        for group in self.groups:
            group.add_students(StudentsList(
                init_repository.students_from_group(group.group_name)
            ))
        for pw_data in init_repository.practical_works():
            group = next((g for g in self.groups if g.group_name in pw_data['group']), None)  # TODO: изменить получение группы по имени
            if group is not None:
                practical_work = PracticalWork(pw_data['theme'], pw_data['name'])
                for task in pw_data['tasks']:
                    practical_work.add_task(TaskInPW(**task))
                group.add_practical_work(practical_work)

    def __str__(self) -> str:
        result = ''
        for group in self.groups:
            result += group.group_name + '\n'
            result += 'Состав группы:\n'
            for i, std in enumerate(group.students.items, start=1):
                result += f'{i:2}) {std}\n'
            result += 'Практические работы:\n'
            for pw in group.practical_works:
                result += f'{pw.name} {pw.theme.value}\n'
                for task in pw.tasks:
                    result += f'  {task.group_file}] {task.name}\n'
        return result

    def pw_name_with_group_list(self) -> List[Tuple[str, str]]:
        result = list()
        for group in self.groups:
            result += [(group.group_name, pw_name) for pw_name in group.pw_name_list()]
        return result

    def find_solutions(self, pw):
        group_name, pw_name = pw
        group: Group = next(
            (g for g in self.groups if g.group_name == group_name), None
        )  # TODO: изменить получение группы по имени
        self.solutions.find_solutions(group.prepare_data_for_find_solutions(pw_name))
        return len(self.solutions.items)
