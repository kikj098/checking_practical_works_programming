from enum import Enum
from itertools import combinations


REPLACE_CHAR = '\u20e0'


class ContainType(Enum):
    single = ''  # найти одно совпадение
    all = ' & '  # найти для каждого элемента одно совпадение
    order = ' &> '  # найти совпадения элементов по порядку


def del_chars(s, chars):
    for c in chars:
        s = s.replace(c, '')
    return s


class SolutionCheck:
    def __init__(self):
        pass

    def check(self, real_out):
        pass


class PatternCheck(SolutionCheck):
    def __init__(self, expected_out, excluded_chars):
        super().__init__()
        self.expected_out = expected_out
        self.excluded_chars = excluded_chars
        self.matches = None

    def check(self, real_out):
        # генерация сочетаний
        combs = []
        for size in range(len(self.excluded_chars)+1):
            combs += [set(x) for x in combinations(self.excluded_chars, size)]
        # проверка совпадения вывода
        outs_for_equ = {
            str(chars): del_chars(self.expected_out, chars) == del_chars(real_out, chars) for chars in combs
        }
        self.matches = [key for key in outs_for_equ if outs_for_equ[key]]

        result = len(self.matches) > 0
        # логи в зависимости от результата
        if result:
            min_len = min(len(x) for x in self.matches)
            log = [x for x in self.matches if len(x) == min_len]
        else:
            log = [
                'expected-: ' + del_chars(self.expected_out, self.excluded_chars),
                'real-: ' + del_chars(real_out, self.excluded_chars)
            ]

        return result, log


class ContainedCheck(SolutionCheck):
    def __init__(self, contains_args, not_contain_args):
        super().__init__()
        self.contains_args = contains_args
        self.not_contain_args = not_contain_args

        if self.contains_args is None:
            self.contains = None
        elif self.contains_args.find(ContainType.order.value) > -1:
            self.contains = self.contains_args.split(ContainType.order.value)
            self.contains_type = ContainType.order
        elif self.contains_args.find(ContainType.all.value) > -1:
            self.contains = self.contains_args.split(ContainType.all.value)
            self.contains_type = ContainType.all
        else:
            self.contains = [self.contains_args]
            self.contains_type = ContainType.single

        if self.not_contain_args is None:
            self.not_contain = None
        elif self.not_contain_args.find(ContainType.all.value) > -1:
            self.not_contain = self.not_contain_args.split(ContainType.all.value)
        else:
            self.not_contain = [self.not_contain_args]

    def check(self, real_out):
        self.contains_ok = self.not_contain_ok = None
        if self.contains is not None:
            if self.contains_type == ContainType.single:
                count_el = real_out.count(self.contains[0])
                self.contains_ok = count_el == 1
            if self.contains_type == ContainType.all:
                self.contains_ok = True
                found_positions = set()
                # ломается на подстроках, включённых в другие подстроки
                for element in self.contains:
                    pos = real_out.find(element)
                    self.contains_ok = self.contains_ok and pos > -1 and pos not in found_positions
                    found_positions.add(pos)
                    real_out = real_out.replace(element, REPLACE_CHAR * len(element), 1)
            if self.contains_type == ContainType.order:
                self.contains_ok = True
                last = -1
                # ломается на подстроках, включённых в другие подстроки
                for element in self.contains:
                    pos = real_out.find(element)
                    self.contains_ok = self.contains_ok and pos > -1 and pos > last
                    last = pos
                    real_out = real_out.replace(element, REPLACE_CHAR*len(element), 1)
        if self.not_contain is not None:
            self.not_contain_ok = True
            # ломается на подстроках, включённых в другие подстроки?
            for element in self.not_contain:
                pos = real_out.find(element)
                self.not_contain_ok = self.not_contain_ok and pos == -1

        result = (self.contains_ok or self.contains_ok is None) and (self.not_contain_ok or self.not_contain_ok is None)
        # логи в зависимости от результата
        if self.contains_ok is not None:
            log = [
                'real-: ' + real_out.replace('\n', '\\n'),
                'contans: ' + self.contains_args.replace('\n', '\\n')
            ]
        if self.not_contain_ok is not None:
            log = [
                'real-: ' + real_out.replace('\n', '\\n'),
                'not-contain: ' + self.not_contain_args.replace('\n', '\\n')
            ]
        return result, log


