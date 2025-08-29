# coding: utf8

import subprocess
import sys
from pprint import pprint
import os
from itertools import product

U_UTF8 = [128, 129, 131, 132, 133, 134, 136, 137, 140, 142, 146, 154, 155, 157, 176, 177, 178, 180, 181, 184, 185, 186, 189, 190, 208, 209]
U_CP866 = [10, 13, 52, 54, 59, 138, 160, 161, 162, 163, 164, 165, 168, 169, 170, 173, 174, 224, 225, 226, 227, 228, 229, 230, 232, 233, 235, 236, 237, 238, 239]


tests = ['0 0 0', '0 0 1.5', '0 2 -6', '2 1 -3', '1 6 9', '-1 -1 -2']
students = [x[:-1] for x in open(r'D:\pythonProject\PWC_extreme\9В', encoding='utf-8').readlines()]
pcs = {'k27', 'l-29'} | {f'27-{x}' for x in range(1, 14)}


for pc, student in product(sorted(pcs), students):
    path = os.path.join(
        f'\\\\{pc}', 'D', '9 классы', 'groups/9В', student, 'pascal', '08_quadratic_equations', 'equations.exe'
    )
    outputs = []
    not_error = True
    encoding = None
    if os.path.exists(path):
        for test in tests:
            result = subprocess.run(
                path,
                #encoding='cp1251',
                capture_output=True,
                #text=True,
                input=bytes(test, 'utf-8'),
            )
            if result.stderr == b'':
                utf8 = cp866 = 0
                for x in result.stdout:
                    if x in U_UTF8:
                        utf8 += 1
                    elif x in U_CP866:
                        cp866 += 1
                encoding = 'cp866' if cp866 > utf8 else 'utf-8'
                stdout = result.stdout.decode(encoding)
                outputs.append((test, stdout))
            else:
                print(student, pc, test, '\n', result.stderr.decode('utf-8'))
                not_error = False
        if not_error:
            print('result', student, pc, encoding)
            for t, o in outputs:
                print(t, '\n',  o)

