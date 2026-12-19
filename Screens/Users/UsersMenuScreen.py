from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Screens.Users.ShowUsersScreen import clsShowUsersScreen
from Screens.Users.AddUserScreen import clsAddUserScreen
from Screens.Users.UpdateUserScreen import clsUpdateUserScreen
from Screens.Users.DeleteUserScreen import clsDeleteUserScreen
from Screens.Users.FindUserScreen import clsFindUserScreen


class clsUsersMenuScreen:

    @staticmethod
    def ShowUsersMenuScreen():
        while True:
            clsScreen.Clear_Screen()
            clsScreen._Print_Title(
                "Users Manage",
                f"\nUser : {clsGlobal.CurrentUser.FirstName}"
            )

            print("\n1) Show Users")
            print("2) Add")
            print("3) Update")
            print("4) Delete")
            print("5) Find")
            print("0) Back")

            Choice = clsInputValidate.Read_Num_Between(0, 5, "Choose : ")

            if Choice == 0:
                clsScreen.Press_Enter_To_Return("Press Enter to return to Main Screen...")
                return
            elif Choice == 1:
                clsShowUsersScreen.ShowUsersScreen()
            elif Choice == 2:
                clsAddUserScreen.ShowAddUserScreen()
            elif Choice == 3:
                clsUpdateUserScreen.ShowUpdateUserScreen()
            elif Choice == 4:
                clsDeleteUserScreen.ShowDeleteUserScreen()
            elif Choice == 5:
                clsFindUserScreen.ShowFindUserScreen()
