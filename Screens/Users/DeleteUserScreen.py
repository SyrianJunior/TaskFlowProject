from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen
from Services.clsUserSer import clsUserSer


class clsDeleteUserScreen:

    @staticmethod
    def ShowDeleteUserScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Delete User Screen")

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

            if User is None:
                print("User Not Found!")
                return

            print("Found :", User)

            ProjectsCount, TasksCount = clsUserSer.Get_Owned_Data_Count(User.Id)

            if ProjectsCount > 0:
                print(
                    f"Warning : this user owns {ProjectsCount} project(s) "
                    f"and {TasksCount} task(s). They will be deleted too!"
                )

            if not clsInputValidate.Read_Yes_No(
                "Are you sure you want to delete? (y/n) : "
            ):
                print("Cancelled.")
                return

            clsUserSer.Delete(User.Id, clsGlobal.CurrentUser.Id)
            print("User Deleted.")

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
