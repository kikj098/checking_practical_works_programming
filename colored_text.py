def good_or_bad(is_ok, string):
    color_start = '\033[32m' if is_ok else '\033[31m'
    color_stop = '\033[0m'
    return color_start + string + color_stop


def good_normal_or_bad(state, string):
    colored = {
        0: '\033[31m',
        1: '\033[33m',
        2: '\033[32m',
    }
    color_start = colored[state]
    color_stop = '\033[0m'
    return color_start + string + color_stop
