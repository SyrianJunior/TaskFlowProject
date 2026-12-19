from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsProjectSer import clsProjectSer


class clsUpdateProjectScreen:

    @staticmethod
    def ShowUpdateProjectScreen(ProjectId):
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Update Project")

        UserId = clsGlobal.CurrentUser.Id

        try:
            Project = clsProjectSer.Get_Owned_Project(ProjectId, UserId)

            print("Current :", Project)
            print("(Press Enter to keep the current value)")

            Name = clsInputValidate.Read_String(
                f"name [{Project.Name}] : ", AllowEmpty=True
            )
            Description = clsInputValidate.Read_String(
                f"description [{Project.Description}] : ", AllowEmpty=True
            )

            if Name == "" and Description == "":
                print("Nothing changed.")
                return

            Project = clsProjectSer.Update(ProjectId, UserId, Name, Description)
            print("Updated :", Project)

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
