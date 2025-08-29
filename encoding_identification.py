U_UTF8 = [128, 129, 131, 132, 133, 134, 136, 137, 140, 142, 146, 154, 155, 157, 176, 177, 178, 180, 181, 184, 185,
          186, 189, 190, 208, 209]
U_CP866 = [10, 13, 52, 54, 59, 138, 160, 161, 162, 163, 164, 165, 168, 169, 170, 173, 174, 224, 225, 226, 227, 228,
           229, 230, 232, 233, 235, 236, 237, 238, 239]


def ident_encode(s):
    """
    defines the encoding of a byte string containing Russian letters, if the encoding is utf-8 or cp866
    :param s:str:
    :return str:
    """
    return 'utf-8'
    # utf8 = cp866 = 0
    # for x in s:
    #
    #     if x in U_UTF8:
    #         utf8 += 1
    #     elif x in U_CP866:
    #         cp866 += 1
    # return 'cp866' if cp866 > utf8 else 'utf-8'
