from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsProjectSer import clsProjectSer


class clsDeleteProjectScreen:

    @staticmethod
    def ShowDeleteProjectScreen(ProjectId):
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Delete Project")

        try:
            Project = clsProjectSer.Get_Owned_Project(
                ProjectId, clsGlobal.CurrentUser.Id
            )

            print("Found :", Project)

            if not clsInputValidate.Read_Yes_No(
                "Are you sure you want to delete this project? (y/n) : "
            ):
                print("Cancelled.")
                return

            clsProjectSer.Delete(ProjectId, clsGlobal.CurrentUser.Id)
            print("Project Deleted.")

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
