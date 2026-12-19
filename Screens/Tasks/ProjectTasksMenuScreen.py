from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsProjectSer import clsProjectSer

from Screens.Tasks.ShowTasksScreen import clsShowTasksScreen
from Screens.Tasks.AddTaskScreen import clsAddTaskScreen
from Screens.Tasks.UpdateTaskScreen import clsUpdateTaskScreen
from Screens.Tasks.SetTaskDoneScreen import clsSetTaskDoneScreen
from Screens.Tasks.DeleteTaskScreen import clsDeleteTaskScreen


class clsProjectTasksMenuScreen:

    @staticmethod
    def ShowProjectTasksMenuScreen(ProjectId):

        while True:
            Project = clsProjectSer.Find_By_Id(ProjectId)

            # The project no longer exists
            if Project is None:
                return

            clsScreen.Clear_Screen()
            clsScreen._Print_Title("Tasks Menu", f"{Project.Name} [{Project.Id}]")

            print("\n1) Show Tasks")
            print("2) Add Task")
            print("3) Update Task Title")
            print("4) Mark Done / Not Done")
            print("5) Delete Task")
            print("0) Back")

            Choice = clsInputValidate.Read_Num_Between(0, 5, "Choose : ")

            if Choice == 0:
                return
            elif Choice == 1:
                clsShowTasksScreen.ShowTasksScreen(ProjectId)
            elif Choice == 2:
                clsAddTaskScreen.ShowAddTaskScreen(ProjectId)
            elif Choice == 3:
                clsUpdateTaskScreen.ShowUpdateTaskScreen(ProjectId)
            elif Choice == 4:
                clsSetTaskDoneScreen.ShowSetTaskDoneScreen(ProjectId)
            elif Choice == 5:
                clsDeleteTaskScreen.ShowDeleteTaskScreen(ProjectId)
