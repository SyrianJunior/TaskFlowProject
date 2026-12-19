from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsProjectSer import clsProjectSer

from Screens.Tasks.ProjectTasksMenuScreen import clsProjectTasksMenuScreen


class clsMyTasksScreen:

    @staticmethod
    def ShowMyTasksScreen():
        UserId = clsGlobal.CurrentUser.Id

        while True:
            clsScreen.Clear_Screen()
            clsScreen._Print_Title("My Tasks", "Choose a project")

            Projects = clsProjectSer.Get_User_Projects(UserId)

            if not Projects:
                print("\nYou don't have any projects yet.")
                clsScreen.Press_Enter_To_Return()
                return

            print()
            for Index, Project in enumerate(Projects, start=1):
                print(f"{Index}) {Project.Name}")

            Choice = clsInputValidate.Read_Num_Between(
                0, len(Projects), "\nProject number (0 to go back) : "
            )

            if Choice == 0:
                return

            clsProjectTasksMenuScreen.ShowProjectTasksMenuScreen(Projects[Choice - 1].Id)
