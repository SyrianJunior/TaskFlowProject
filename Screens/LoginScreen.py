from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen
from Services.clsUserSer import clsUserSer


class clsLoginScreen(clsScreen):

    @staticmethod
    def ShowLoginScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Login Screen", "Leave Gmail empty to exit")

        while True:
            Gmail = clsInputValidate.Read_String("gmail : ", AllowEmpty=True)

            if Gmail == "":
                clsScreen.Press_Enter_To_Return("Press Enter to exit TaskFlow...")
                return False

            Password = clsInputValidate.Read_String("password : ")

            try:
                User = clsUserSer.Login(Gmail, Password)
                print(f"Welcome {User.Full_Name()} ({User.Role})")
                clsGlobal.CurrentUser = User
                return True

            except ValueError as Error:
                print(Error)
                clsScreen.Press_Enter_To_Return("Press Enter to try again...")
                clsScreen.Clear_Screen()
                clsScreen._Print_Title("Login Screen", "Leave Gmail empty to exit")
