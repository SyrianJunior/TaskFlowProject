from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsTaskSer import clsTaskSer


class clsSearchTasksScreen:

    @staticmethod
    def ShowSearchTasksScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Search Tasks")

        try:
            Text = clsInputValidate.Read_String("Task title contains : ")

            Results = clsTaskSer.Search(clsGlobal.CurrentUser.Id, Text)

            if not Results:
                print("\nNo tasks found.")
                return

            for Index, (Project, Task) in enumerate(Results, start=1):
                Mark = "x" if Task.Done else " "
                print(f"\n{Index}) [{Mark}] {Task.Title}")
                print(f"   Project : {Project.Name}")

            print(f"\nFound : {len(Results)} task(s)")

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
