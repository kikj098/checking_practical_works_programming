from itertools import product
from pwc_types.theme_type import PWTheme


class Solution:
    def __init__(self, file_manager, group, pw_name, std, task_name):
        self.file_manager = file_manager
        self.group = group
        self.pw_name = pw_name
        self.student = std
        self.task_name = task_name


class PythonSolution(Solution):
    def __init__(self, file_manager, result, group, pw_name, std, task_name):
        super().__init__(file_manager, group, pw_name, std, task_name)
        self.file_path = result


class PascalSolution(Solution):
    def __init__(self, file_manager, result, group, pw_name, std, task_name):
        super().__init__(file_manager, group, pw_name, std, task_name)
        self.code_file_path = result

        self.file_manager.compile_code(self.code_file_path)


SOLUTION_TYPES = {
    PWTheme.python: PythonSolution,
    PWTheme.pascal: PascalSolution
}


class SolutionManager:
    def __init__(self, file_manager):
        self.file_manager = file_manager
        self.items = list()

    def find_solutions(self, data):
        theme = data['theme']
        year = data['year']
        group = data['group']
        pw_name = data['pw_name']
        for std, task_name in product(data['students'], data['tasks']):
            result = self.file_manager.find_code_file(
                theme, year, group, pw_name, std, task_name
            )
            if result is not None:
                solution = SOLUTION_TYPES[theme](
                    self.file_manager, result, group, pw_name, std, task_name
                )
                self.items.append(solution)
