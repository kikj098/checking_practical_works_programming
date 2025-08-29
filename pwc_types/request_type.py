from dataclasses import dataclass
from enum import Enum
from typing import Union


class Terminate(Enum):
    """ Единичный тип данных. Означает что программу пора завершить. """
    must_terminate = 1


class Show(Enum):
    """"""
    pws = 1
    students = 2


@dataclass
class FindSolution:
    """"""
    pw_number: int


Request = Union[Terminate, Show, FindSolution]
