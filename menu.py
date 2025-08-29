PATH_TO_STDS_DIRS = r'D:\Файлы учеников за 28-04-23\{year}{letter}'


class Menu:
    def items_for_print(self):
        pass

    def choice(self, number):
        pass


class PWSMenu(Menu):
    def __init__(self, pws, action):
        self.pws = pws
        self.items = [f"{pw['year']}{pw['letter']} {pw['pw_name']}" for pw in self.pws]
        self.action = action

    def items_for_print(self):
        return enumerate(self.items, start=1)

    def choice(self, numbers):
        for i in numbers:
            pw = self.pws[i-1]
            self.action(PATH_TO_STDS_DIRS, pw)


class StudentsMenu(Menu):
    def __init__(self, students, action):
        self.items = students

    def items_for_print(self):
        return enumerate(['Выбрать всех']+self.items, start=0)

    def choice(self, numbers):
        pass


def print_menu(items, header=None):
    if header is not None:
        print(header)
    for number, item in items:
        print(f'{number}) {item}')
