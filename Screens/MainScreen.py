from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Screens.Users.UsersMenuScreen import clsUsersMenuScreen
from Screens.Users.MyProfileScreen import clsMyProfileScreen
from Screens.Projects.MyProjectsScreen import clsMyProjectsScreen
from Screens.Projects.EditProjectScreen import clsEditProjectScreen
from Screens.Projects.AddProjectScreen import clsAddProjectScreen
from Screens.Tasks.MyTasksScreen import clsMyTasksScreen
from Screens.Search.SearchMenuScreen import clsSearchMenuScreen


class clsMainScreen:

    @staticmethod
    def ShowMainScreen():
        IsAdmin = clsGlobal.CurrentUser.Role == "Admin"

        while True:
            # Read the current user in every round: his data can change ( My Profile )
            CurrentUser = clsGlobal.CurrentUser

            clsScreen.Clear_Screen()
            clsScreen._Print_Title(
                "Main Screen",
                f"\nUser : {CurrentUser.FirstName}"
            )

            print("1) My Projects")
            print("2) Edit Project")
            print("3) Add Project")
            print("4) My Tasks")
            print("5) Search")
            print("6) My Profile")

            if IsAdmin:
                print("7) Manage Users")

            print("0) Logout")

            MaxChoice = 7 if IsAdmin else 6
            Choice = clsInputValidate.Read_Num_Between(0, MaxChoice, "Choose : ")

            if Choice == 0:
                clsScreen.Press_Enter_To_Return("Press Enter to return to Login Screen...")
                return
            elif Choice == 1:
                clsMyProjectsScreen.ShowMyProjectsScreen()
            elif Choice == 2:
                clsEditProjectScreen.ShowEditProjectScreen()
            elif Choice == 3:
                clsAddProjectScreen.ShowAddProjectScreen()
            elif Choice == 4:
                clsMyTasksScreen.ShowMyTasksScreen()
            elif Choice == 5:
                clsSearchMenuScreen.ShowSearchMenuScreen()
            elif Choice == 6:
                clsMyProfileScreen.ShowMyProfileScreen()
            elif Choice == 7 and IsAdmin:
                clsUsersMenuScreen.ShowUsersMenuScreen()
