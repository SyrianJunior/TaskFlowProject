from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsUserSer import clsUserSer


class clsSetupScreen:

    @staticmethod
    def ShowSetupScreenIfNeeded() -> bool:
        """Returns True if the program can continue , False if the user cancelled."""

        if clsUserSer.Has_Users():
            return True

        clsScreen.Clear_Screen()
        clsScreen._Print_Title("First Run Setup", "Create the first Admin account")

        print("\nNo users were found. (Leave firstname empty to exit)")

        Firstname = clsInputValidate.Read_String("firstname : ", AllowEmpty=True)

        if Firstname == "":
            return False

        Lastname = clsInputValidate.Read_String("lastname : ")
        Gmail = clsInputValidate.Read_Gmail("gmail : ")

        while True:
            Password = clsInputValidate.Read_Password("password : ")

            if clsInputValidate.Read_String("confirm password : ") == Password:
                break

            print("The passwords do not match! , Try Again.")

        try:
            User = clsUserSer.Create_First_Admin(Firstname, Lastname, Gmail, Password)
            print("Admin account created :", User)

        except ValueError as Error:
            print(Error)
            clsScreen.Press_Enter_To_Return()
            return False

        clsScreen.Press_Enter_To_Return("Press Enter to go to the Login Screen...")
        return True
