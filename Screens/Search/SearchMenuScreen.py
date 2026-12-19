from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Screens.Search.SearchProjectsScreen import clsSearchProjectsScreen
from Screens.Search.SearchTasksScreen import clsSearchTasksScreen


class clsSearchMenuScreen:

    @staticmethod
    def ShowSearchMenuScreen():

        while True:
            clsScreen.Clear_Screen()
            clsScreen._Print_Title("Search")

            print("\n1) Search Projects")
            print("2) Search Tasks")
            print("0) Back")

            Choice = clsInputValidate.Read_Num_Between(0, 2, "Choose : ")

            if Choice == 0:
                return
            elif Choice == 1:
                clsSearchProjectsScreen.ShowSearchProjectsScreen()
            elif Choice == 2:
                clsSearchTasksScreen.ShowSearchTasksScreen()
