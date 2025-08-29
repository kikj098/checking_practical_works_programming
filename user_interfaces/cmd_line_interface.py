from pwc_types.request_type import Terminate, Show, FindSolution


def print_menu(items, header=None):
    if header is not None:
        print(header)
    for number, item in items:
        print(f'{number:2}) {item}')


class ComandLineInterface:
    def __init__(self):
        pass

    def request(self):
        line = input('>> ')

        match line:
            case 'exit' | ' ':
                return Terminate.must_terminate
            case 'pws':
                return Show.pws
            case cmd if cmd.find('pw ') == 0 and cmd[3:].isnumeric():
                command, number = cmd.split()
                return FindSolution(int(number))

    def response(self, response_data):
        type, data = response_data
        if type == 'menu':
            print_menu(data)
        elif type == 'report_find':
            print(f'Найдено {data} решений.')
        print(response_data)
