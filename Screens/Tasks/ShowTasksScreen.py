from HelpTools.Global import clsGlobal
from HelpTools.Screen import clsScreen

from Services.clsTaskSer import clsTaskSer


class clsShowTasksScreen:

    @staticmethod
    def ShowTasksScreen(ProjectId):
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Project Tasks")

        try:
            Tasks = clsTaskSer.Get_Project_Tasks(ProjectId, clsGlobal.CurrentUser.Id)

            if not Tasks:
                print("\nThis project has no tasks yet.")
                return

            print()
            for Index, Task in enumerate(Tasks, start=1):
                Mark = "x" if Task.Done else " "
                print(f"{Index}) [{Mark}] {Task.Title}")

            DoneCount = sum(1 for Task in Tasks if Task.Done)
            print(f"\nDone : {DoneCount} / {len(Tasks)}")

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
