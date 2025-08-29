from functools import reduce
from solution_check import ContainType, PatternCheck, ContainedCheck


class Instruction:
    def __init__(self, file_name, year, letter, number=''):
        with open(file_name, encoding='utf-8') as instruct_file:
            pw_instruction = instruct_file.read().splitlines()
        # self.year, self.letter, *other = pw_instruction.pop(0).split()
        # if len(other) == 1:
        #     self.number = other[0]
        # else:
        #     self.number = ''
        self.year = year
        self.letter = letter
        self.number = number
        self.theme = pw_instruction.pop(0)
        self.pw_name = pw_instruction.pop(0)
        self.tasks = {}

        for task in pw_instruction:
            task_name = task_filename = tests_name = None
            if ' ' in task:
                task, tests_name = task.split()
            if '/' in task:
                task, task_filename = task.split('/')
            task_name = task
            if task_filename is None:
                task_filename = task
            if tests_name is None:
                tests_name = task

            self.tasks[task_name] = {}
            self.tasks[task_name]['filename'] = task_filename
            self.tasks[task_name]['tests'] = {}
            with open(f'task_tests\\{tests_name}', encoding='utf-8') as tests:
                task_tests_file = tests.read().splitlines()
            test_input = test_eout = None
            contained_args = []
            for line in task_tests_file:
                match line:
                    case '-':
                        test_checks = []
                        if test_eout is not None:
                            test_checks.append(PatternCheck(test_eout, ': \n'))
                        for contains_args, not_contain_args in contained_args:
                            test_checks.append(ContainedCheck(contains_args, not_contain_args))
                        assert test_input is not None
                        self.tasks[task_name]['tests'][test_input] = test_checks
                        test_input = test_eout = None
                        contained_args = []
                    case eout if eout.find('-eout ') == 0:
                        test_eout = eout[eout.find(' ') + 1:].replace('\\n', '\n')
                    case contains if contains.find('-contains ') == 0:
                        contained_args.append([contains[contains.find(' ') + 1:].replace('\\n', '\n'), None])
                    case not_contain if not_contain.find('-not-contain ') == 0:
                        not_contain_args = not_contain[not_contain.find(' ') + 1:].replace('\\n', '\n')
                        if contained_args[-1][1] is None:
                            contained_args[-1][1] = not_contain_args
                        else:
                            contained_args.append([None, not_contain_args])
                    case _:
                        test_input = line.replace('\\n', '\n')

    def __str__(self):
        concat = lambda n: reduce(lambda a, x: a + x, n)
        tasks: str = concat([
            f'\n{task_name}' + concat([
                concat([
                    '\n{} {}'.format(key, str(test[key]).replace("\n", "\\n")) for key in test
                ]) for test in self.tasks[task_name]
            ]) for task_name in self.tasks
        ])
        return (
            f'{self.year} {self.letter} {self.pw_name} {self.theme}'
            f'{tasks}'
        )

    def classname(self):
        return self.year + self.letter

    def group(self):
        return self.classname() + ('' if len(self.number) == 0 else ('-' + self.number))

    def get_test(self, task, test_in):
        return next((d for d in self.tasks.get(task) if d.get('in') == test_in), None)
