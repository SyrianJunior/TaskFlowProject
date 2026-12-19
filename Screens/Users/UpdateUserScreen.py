from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen
from Services.clsUserSer import clsUserSer

from HelpTools.Global import clsGlobal


class clsUpdateUserScreen:

    @staticmethod
    def ShowUpdateUserScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Update User Screen")

        try:
            print("Find by :")
            print("1) ID")
            print("2) Gmail")

            Choice = clsInputValidate.Read_Num_Between(1, 2, "Choose : ")

            if Choice == 1:
                User = clsUserSer.Find_By_Id(clsInputValidate.Read_String("id : "))
            else:
                User = clsUserSer.Find_By_Gmail(clsInputValidate.Read_String("gmail : "))

            if User is None:
                print("User Not Found!")
                return

            print("Current :", User)
            print("(Press Enter to keep the current value)")

            Firstname = clsInputValidate.Read_String(f"firstname [{User.FirstName}] : ", AllowEmpty=True)
            Lastname = clsInputValidate.Read_String(f"lastname [{User.LastName}] : ", AllowEmpty=True)
            Gmail = clsInputValidate.Read_String(f"gmail [{User.Gmail}] : ", AllowEmpty=True)
            Password = clsInputValidate.Read_String("password [Enter to keep] : ", AllowEmpty=True)

            Role = ""

            # An Admin can change the role of the other users ( not his own )
            if clsGlobal.CurrentUser.Role == "Admin" and User.Id != clsGlobal.CurrentUser.Id:
                if User.Role != "Admin":
                    if clsInputValidate.Read_Yes_No("Make him Admin? (y/n) : "):
                        Role = "Admin"
                else:
                    if clsInputValidate.Read_Yes_No("Make him a normal User? (y/n) : "):
                        Role = "User"

            if Firstname == "" and Lastname == "" and Gmail == "" and Password == "" and Role == "":
                print("Nothing changed.")
                return

            try:
                if Firstname != "" or Lastname != "" or Gmail != "" or Password != "":
                    User = clsUserSer.Update(User, Firstname, Lastname, Gmail, Password)

                if Role != "":
                    User = clsUserSer.Set_Role(User.Id, clsGlobal.CurrentUser.Id, Role)

                print("Updated :", User)
            except ValueError as Error:
                print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
