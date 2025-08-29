class PWCheckController:
    def __init__(self, model, user, solutions):
        self.model = model
        self.user = user

    def run(self):
        groups = self.model.get_group_names()
        practical_works = self.model.get_pw_names()
        # выбрать группы и работы
        chosen_targets = self.user.choice_groups(groups, practical_works)
        # найти файлы работ
        self.solutions.find(chosen_targets)
        # проверить работы
        check_report = self.solutions.check()
        # сообщить результат
        print(check_report)
