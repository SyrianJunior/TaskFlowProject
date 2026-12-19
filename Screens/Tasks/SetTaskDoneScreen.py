from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsTaskSer import clsTaskSer


class clsSetTaskDoneScreen:

    @staticmethod
    def ShowSetTaskDoneScreen(ProjectId):
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Mark Done / Not Done")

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

            print("\n1) Mark Done")
            print("2) Mark Not Done")
            Status = clsInputValidate.Read_Num_Between(1, 2, "Choose : ")

            Task = clsTaskSer.Set_Done(Task.Id, UserId, Status == 1)
            print("Updated :", Task)

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
