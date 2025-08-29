import json
from pwc_types.theme_type import PWTheme


class InitRepository:
    pass


class JSONInitRepository(InitRepository):
    def __init__(self):
        self.all_groups = json.load(open('json_repository/groups_22_23.json', encoding='utf-8'))
        self.all_students = json.load(open('json_repository/students_22_23.json', encoding='utf-8'))
        self.all_pws = json.load(open('json_repository/pws_22_23.json', encoding='utf-8'))
        self.all_tests = json.load(open('json_repository/pw_tests_22_23.json', encoding='utf-8'))

    def groups(self):
        for group in self.all_groups:
            yield group

    def students_from_group(self, group_name: str):
        return self.all_students[group_name]

    def _task_from_pw(self, tasks_list: list):
        return tasks_list

    def practical_works(self):
        for pw in self.all_pws:
            yield {
                'group': pw['group'],
                'theme': PWTheme(pw['theme']),
                'name': pw['name'],
                'tasks': self._task_from_pw(pw['tasks'])
            }
