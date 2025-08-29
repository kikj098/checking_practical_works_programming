from typing import List

from pwc_types.theme_type import PWTheme


class StudentsList:
    def __init__(self, students: list):
        self.items = students


class TaskInPW:
    def __init__(self, name: str, test_block: str, group: int):
        self.name = name
        self.test_block = test_block
        self.group = group


class PracticalWork:
    def __init__(self, theme: PWTheme, name: str):
        self.theme = theme
        self.name = name
        self.tasks = list()

    def add_task(self, task: TaskInPW):
        self.tasks.append(task)


class Group:
    def __init__(self, year: str, letter: str):
        self.year = year
        self.letter = letter
        self.students = None
        self.practical_works = list()

    def add_students(self, students_list: StudentsList):
        self.students = students_list

    def add_practical_work(self, pw: PracticalWork):
        self.practical_works.append(pw)

    def pw_name_list(self) -> List[str]:
        return [pw.name for pw in self.practical_works]

    @property
    def group_name(self) -> str:
        return self.year + self.letter

    def prepare_data_for_find_solutions(self, pw_name):
        # Заменить на формирование заявки на поиск решений
        practical_work: PracticalWork = next(
            (pw for pw in self.practical_works if pw.name == pw_name), None
        )  # TODO: изменить получение ПР по имени
        return {
            'year': self.year,
            'group': self.group_name,
            'theme': practical_work.theme,
            'pw_name': pw_name,
            'students': self.students.items,
            'tasks': [task.name for task in practical_work.tasks]
        }


class GradingRules:
    pass
