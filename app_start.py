from pwc_application import Application
from user_interfaces.cmd_line_interface import ComandLineInterface
from pwc_models.pwc_model import PWCModel
from file_system_interfaces.initialisation_repositories import JSONInitRepository  # TextInitRepository?
from file_system_interfaces.report_repositories import TextReportRepository  # HtmlInitRepository?
from file_system_interfaces.solution_file_managers import LocalDirectorySFM  # StudyRoomSFM


app = Application(
    ComandLineInterface(),
    PWCModel(
        JSONInitRepository(),
        TextReportRepository(),
        LocalDirectorySFM(r'd:\Файлы учеников за 28-04-23\{group_name}')
    )
)

app.run()
