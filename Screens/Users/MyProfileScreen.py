from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsUserSer import clsUserSer


class clsMyProfileScreen:

    @staticmethod
    def ShowMyProfileScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("My Profile")

        try:
            User = clsUserSer.Find_By_Id(clsGlobal.CurrentUser.Id)

            if User is None:
                print("User Not Found!")
                return

            print("Current :", User)
            print("(Press Enter to keep the current value)")

            Firstname = clsInputValidate.Read_String(
                f"firstname [{User.FirstName}] : ", AllowEmpty=True
            )
            Lastname = clsInputValidate.Read_String(
                f"lastname [{User.LastName}] : ", AllowEmpty=True
            )
            Gmail = clsInputValidate.Read_String(
                f"gmail [{User.Gmail}] : ", AllowEmpty=True
            )
            NewPassword = clsInputValidate.Read_String(
                "new password [Enter to keep] : ", AllowEmpty=True
            )

            CurrentPassword = ""

            if NewPassword != "":
                CurrentPassword = clsInputValidate.Read_String("current password : ")

            if Firstname == "" and Lastname == "" and Gmail == "" and NewPassword == "":
                print("Nothing changed.")
                return

            User = clsUserSer.Update_Profile(
                User.Id, Firstname, Lastname, Gmail, NewPassword, CurrentPassword
            )

            # The logged-in user must see his new data
            clsGlobal.CurrentUser = User

            print("Updated :", User)

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
