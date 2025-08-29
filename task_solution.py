import os
import subprocess
import sys

from datetime import datetime
from itertools import product

from encoding_identification import ident_encode
from colored_text import good_or_bad


PASCAL_COMPILER = r'C:\Program Files (x86)\PascalABC.NET\pabcnetcclear.exe'


def del_chars(s, chars):
    for c in chars:
        s = s.replace(c, '')
    return s


def debprint(x):
    print(x)
    return x


class PWSolutions:
    def __init__(self, groups):
        self.groups = groups
        self.items = []

    def students(self):
        return sorted(set(solution.student for solution in self.items))

    def find_solutions(self, template, pw, pcs=('', )):
        year = pw['year']
        letter = pw['letter']
        theme = pw['theme']
        pw_name = pw['pw_name']
        tasks = pw['tasks']
        group_paths = []
        for pc in pcs:
            group_paths.append(template.format(**locals()))

        std_paths = []
        for group_dir in group_paths:
            for dir in os.listdir(group_dir):
                student_path = os.path.join(group_dir, dir)
                pw_path = os.path.join(student_path, theme, pw_name)
                student_lastname: bool | str = next((
                    student for student in sorted(self.groups[year + letter], reverse=True)
                    if dir.lower().find(student.lower()) >= 0
                ), False)
                if os.path.isdir(student_path) and student_lastname and os.path.exists(pw_path):
                    for group_number, task_group in enumerate([task_group for task_group in tasks], start=1):
                        for task in task_group:
                            task_name = task['task_name']
                            if theme == 'Pascal':
                                full_code_file_name = os.path.join(pw_path, f'{task_name}.pas')
                                full_exe_file_name = os.path.join(pw_path, f'{task_name}.exe')
                                if os.path.exists(full_code_file_name):
                                    self.items.append(PascalTaskSolution(
                                        student_lastname,
                                        pw_name,
                                        task_name,
                                        full_code_file_name,
                                        full_exe_file_name,
                                        group_number
                                    ))
                            else:
                                full_file_name = os.path.join(pw_path, f'{task_name}.py')
                                if os.path.exists(full_file_name):
                                    self.items.append(PythonTaskSolution(
                                        student_lastname,
                                        pw_name,
                                        task_name,
                                        full_file_name,
                                        group_number
                                    ))
        print(*self.items, sep='\n')


class TaskSolution:
    def __init__(self, std, pw, task_name, path_code, task_group=0):
        self.student = std
        self.pw_name = pw
        self.is_tested = False
        self.task_group = task_group
        self.task_name = task_name

        self.code = open(path_code, encoding='utf-8').read()

        self.exec_object = None
        self.runs = dict()
        self.all_runs = None
        self.success_runs = None
        self.solution_success = None

    def start_solution(self):
        pass

    @property
    def ready_to_run(self):
        return True

    def run_test(self, input_data):
        output_data = error_msg = None
        ok = False
        if self.ready_to_run:
            result = subprocess.run(
                self.exec_object,
                # encoding='cp1251',
                capture_output=True,
                # text=True,
                input=bytes(input_data, 'utf-8'),
            )
            ok = result.returncode == 0
            if ok:
                output_data = result.stdout.decode(ident_encode(result.stdout)).replace('\r', '')
            else:
                error_msg = result.stderr.decode(ident_encode(result.stderr))
        else:
            error_msg = 'compilation error'
        return ok, output_data, error_msg

    def run_tests(self, tests):
        # TODO: перейти к интерфейсу run_test?
        if self.ready_to_run:
            for test_input, checks in tests.items():
                result = subprocess.run(
                    self.exec_object,
                    # encoding='cp1251',
                    capture_output=True,
                    # text=True,
                    input=bytes(test_input, 'utf-8'),
                )

                if result.returncode == 0:
                    real_out = result.stdout.decode(ident_encode(result.stdout)).replace('\r', '')
                    check_logs = []
                    success = False
                    if checks:
                        for check in checks:
                            check_success, check_log = check.check(real_out)
                            check_logs += check_log
                            success = success or check_success
                    else:
                        success = True

                    run = {
                        'out': real_out,
                        'err': None,
                        'success': success,
                        'check_logs': check_logs
                    }
                else:
                    run = {
                        'out': None,
                        'err': result.stderr.decode(ident_encode(result.stderr)),
                        'success': False
                    }

                self.runs[test_input] = run

        self.is_tested = True
        self.success_runs = len([x for x in self.runs.values() if x['success']])
        self.all_runs = len(self.runs)
        self.solution_success = self.success_runs == self.all_runs > 0

    def short_report(self):
        report = [
            good_or_bad(self.solution_success, self.task_name) +
            (
                (' пройдено ' + good_or_bad(self.solution_success, f'{self.success_runs}/{self.all_runs}'))
                if self.ready_to_run else
                good_or_bad(self.solution_success, ' compilation error')
            ) +
            f' {self.start_solution()}'
        ]
        return report

    def mid_report(self):
        report = self.short_report()

        for test_in, run in self.runs.items():
            report.append('тест ' + test_in.replace('\n', '\\n') + (' пройден' if run['success'] else ' провален'))

        # for word in 'write', 'then', 'else':
        #     report.append(f'count {word}: {self.code.lower().count(word)}')

        return report

    def full_report(self):
        report = self.short_report()
        for test_in, run in self.runs.items():
            report.append('тест ' + test_in.replace('\n', '\\n') + (' пройден' if run['success'] else ' провален'))

            if run['err'] is not None:
                report.append('RunTimeError\n' + run['err'])
            elif not run['success']:
                report.append('real: ' + run['out'].replace('\n', '\\n'))
                report += run['check_logs']

            # if run.get('eout_report') is not None:
            #     if isinstance(run['eout_report'], str):
            #         report.append('Ожидается|' + run['eout_report'].replace('\n', '\\n'))
            #         report.append('Выводится|' + run["out"].replace('\n', '\\n'))
            #     else:
            #         report.append(f'T: {reduce(lambda a, x: f"{a} {x}", run["eout_report"])}')
            #
            # # contains = run.get('contains_check')
            # # not_contain = run.get('not_contain_check')
            #
            # contained_report = run.get('contained_report')
            # if contained_report is not None:
            #     for key, value in contained_report.items():
            #         success, test = value
            #         report.append(f'{key} {"ok" if success else "fail"}: {test}')
            #
            # # if contains is not None:
            # #     report.append(f'contains {"ok" if isinstance(contains, Ok) else "fail"}: {contains}')
            # # if not_contain is not None:
            # #     report.append(f'not contain {"ok" if isinstance(not_contain, Ok) else "fail"}: {not_contain}')

            if run["err"] is not None:
                report.append('Ошибка времени выполнения: ' + run["err"])

        # for word in 'write', 'then', 'else':
        #     report.append(f'count {word}: {self.code.lower().count(word)}')

        return report


class PythonTaskSolution(TaskSolution):
    def __init__(self, std, pw, task_name, path, task_group=0):
        super().__init__(std, pw, task_name, path, task_group)

        self.path = path
        statinfo = os.stat(self.path)
        self.create = datetime.fromtimestamp(statinfo.st_ctime)
        self.modified = datetime.fromtimestamp(statinfo.st_mtime)

        self.exec_object = [sys.executable, self.path]

    def start_solution(self):
        return self.create.date()


class PascalTaskSolution(TaskSolution):
    def __init__(self, std, pw, task_name, path_code, task_group=0):
        super().__init__(std, pw, task_name, path_code, task_group)

        self.path_code = path_code
        statinfo = os.stat(self.path_code)
        self.create_code = datetime.fromtimestamp(statinfo.st_ctime)
        self.modified_code = datetime.fromtimestamp(statinfo.st_mtime)

        self.path_exe = path_code[:-3] + 'exe'
        does_not_exist_exe = os.path.exists(self.path_exe)
        if does_not_exist_exe:
            statinfo = os.stat(self.path_exe)
            self.create_exe = datetime.fromtimestamp(statinfo.st_ctime)
            self.modified_exe = datetime.fromtimestamp(statinfo.st_mtime)

        result = None
        if True:  # not does_not_exist_exe or self.modified_exe < self.modified_code:
            result = subprocess.run(
                [PASCAL_COMPILER, self.path_code],
                capture_output=True
            )
            # TODO: добавить свойство: не компилируется исполняемый файл
            if os.path.exists(self.path_exe):
                statinfo = os.stat(self.path_exe)
                self.create_exe = datetime.fromtimestamp(statinfo.st_ctime)
                self.modified_exe = datetime.fromtimestamp(statinfo.st_mtime)

        self.is_compiled = result.returncode == 0
        self.exec_object = self.path_exe

    def start_solution(self):
        return self.create_code.date()

    @property
    def ready_to_run(self):
        return self.is_compiled
