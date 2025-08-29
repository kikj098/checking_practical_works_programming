import os
from pwc_types.theme_type import PWTheme


# TODO: перенести в модуль к типу Тема
EXTENSIONS = {
    PWTheme.python: 'py',
    PWTheme.pascal: 'pas'
}


class SolutionFileManager:
    def __init__(self):
        self.in_student_dir_template = r'{theme}\{pw_name}\{task_name}.{extension}'

    def find_code_file(self, theme, year, group, pw_name, student, task_name) -> str | None:
        pass

    # def copy_code_file(self):
    #     pass

    def compile_code(self, code_file_path) -> str | None:
        pass

    def run_program(self):
        pass


class LocalDirectorySFM(SolutionFileManager):
    def __init__(self, template: str):
        super().__init__()
        self.out_student_dir_template = template

    def find_code_file(self, theme, year, group_name, pw_name, student, task_name) -> str | None:
        group_work_directory = self.out_student_dir_template.format(
            group_name=group_name,
            year=year
        )
        if not os.path.exists(group_work_directory):
            return
        for element in os.listdir(group_work_directory):
            if element.lower().find(student.lower()) > -1:
                student_directory = os.path.join(group_work_directory, element)
                break
        else:
            return
        file_path = os.path.join(
            student_directory,
            self.in_student_dir_template.format(
                theme=theme.value,
                pw_name=pw_name,
                task_name=task_name,
                extension=EXTENSIONS[theme]
            )
        )
        return file_path if os.path.exists(file_path) else None


class StudyRoomSFM(SolutionFileManager):
    def __init__(self):
        super().__init__()
