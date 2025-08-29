from practical_works.practical_work import PracticalWork


def output_analiser(output):
    low_output = output.lower()
    return (
        low_output.count('не существует') == 1,
        low_output.count('равносторонний') == 1,
        low_output.count('равнобедренный') == 1,
        low_output.count('разносторонний') == 1,
        low_output.count('прямоугольный') == 1
    )


pw = PracticalWork('triangles_classification')

pw.add_task('for_sides', 'three_sides', (0, 1))
pw.add_task('for_sides_with_epsilon', 'three_sides', (0, 2))
pw.add_task('for_angles', 'two_angles', (3, 4))
pw.add_task('for_angles_with_epsilon', 'two_angles', (3, 5))

pw.add_test_group([
    {'input': '3 4 5', 'analiser': output_analiser, 'expecled_result': (0, 0, 0, 1, 1)},
    {'input': '3 5 14', 'analiser': output_analiser, 'expecled_result': (1, 0, 0, 0, 0)},
    {'input': '3 4 5', 'analiser': output_analiser, 'expecled_result': (0, 0, 0, 1, 1)},
    {'input': '3 4 5', 'analiser': output_analiser, 'expecled_result': (0, 0, 0, 1, 1)},
    {'input': '3 4 5', 'analiser': output_analiser, 'expecled_result': (0, 0, 0, 1, 1)},
])
