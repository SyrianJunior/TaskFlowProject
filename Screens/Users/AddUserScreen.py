from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen
from Services.clsUserSer import clsUserSer


class clsAddUserScreen:

    @staticmethod
    def ShowAddUserScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Add User Screen")

        try:
            Firstname = clsInputValidate.Read_String("Enter Firstname : ")
            Lastname = clsInputValidate.Read_String("Enter Lastname : ")

            while True:
                Gmail = clsInputValidate.Read_Gmail("Enter Gmail : ")

                if clsUserSer.Is_Exist_By_Gmail(Gmail):
                    print("Gmail Is Already Used! ,Retry.")
                else:
                    break

            Password = clsInputValidate.Read_Password()

            try:
                User = clsUserSer.Add_User(Firstname, Lastname, Gmail, Password)
                print("Saved :", User)
            except ValueError as Error:
                print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
