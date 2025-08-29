from dataclasses import dataclass
from functools import reduce


@dataclass
class Group:
    def __init__(self, year, litera, number, students):
        self.year = year
        self.litera = litera
        self.number = number
        self.students = students

    @property
    def classname(self):
        return self.year + self.litera

    @property
    def groupname(self):
        return self.classname + ('' if len(self.number) == 0 else '-' + self.number)

    def __repr__(self):
        return self.groupname + '\n' + reduce(lambda a, s: a + '\n' + s, self.students)
