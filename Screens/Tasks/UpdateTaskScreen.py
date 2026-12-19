from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsTaskSer import clsTaskSer


class clsUpdateTaskScreen:

    @staticmethod
    def ShowUpdateTaskScreen(ProjectId):
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Update Task Title")

        UserId = clsGlobal.CurrentUser.Id

        try:
            Tasks = clsTaskSer.Get_Project_Tasks(ProjectId, UserId)

            if not Tasks:
                print("\nThis project has no tasks yet.")
                return

            print()
            for Index, Task in enumerate(Tasks, start=1):
                Mark = "x" if Task.Done else " "
                print(f"{Index}) [{Mark}] {Task.Title}")

            Choice = clsInputValidate.Read_Num_Between(
                0, len(Tasks), "\nTask number (0 to cancel) : "
            )

            if Choice == 0:
                print("Cancelled.")
                return

            Task = Tasks[Choice - 1]

            Title = clsInputValidate.Read_String(f"New title [{Task.Title}] : ")

            Task = clsTaskSer.Update_Title(Task.Id, UserId, Title)
            print("Updated :", Task)

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
