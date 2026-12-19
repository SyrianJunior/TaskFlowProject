from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsTaskSer import clsTaskSer


class clsAddTaskScreen:

    @staticmethod
    def ShowAddTaskScreen(ProjectId):
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Add Task")

        try:
            Title = clsInputValidate.Read_String("Enter Task Title : ")

            Task = clsTaskSer.Add_Task(ProjectId, clsGlobal.CurrentUser.Id, Title)
            print("Added :", Task)

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
