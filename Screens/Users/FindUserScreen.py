from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen
from Services.clsUserSer import clsUserSer


class clsFindUserScreen:

    @staticmethod
    def ShowFindUserScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Find User Screen")

        try:
            print("Find by :")
            print("1) ID")
            print("2) Gmail")

            Choice = clsInputValidate.Read_Num_Between(1, 2, "Choose : ")

            if Choice == 1:
                User = clsUserSer.Find_By_Id(
                    clsInputValidate.Read_String("id : ")
                )
            else:
                User = clsUserSer.Find_By_Gmail(
                    clsInputValidate.Read_String("gmail : ")
                )

            print(User if User is not None else "User not found!")

        finally:
            clsScreen.Press_Enter_To_Return()
