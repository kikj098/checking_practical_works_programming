from pwc_types.request_type import Terminate, Show, FindSolution


class Application:
    def __init__(self, user_interface, pwc_model):
        self.user_interface = user_interface
        self.pwc_model = pwc_model

    def run(self):
        # print(self.pwc_model)
        while (request := self.user_interface.request()) is not Terminate.must_terminate:
            response = (None, None)
            match request:
                case Show.pws:
                    response = (
                        'menu',
                        enumerate(self.pwc_model.pw_name_with_group_list(), start=1)
                    )
                case FindSolution() as fs:
                    result = self.pwc_model.find_solutions(
                        self.pwc_model.pw_name_with_group_list()[fs.pw_number - 1]
                    )
                    response = ('report_find', result)
            self.user_interface.response(response)
