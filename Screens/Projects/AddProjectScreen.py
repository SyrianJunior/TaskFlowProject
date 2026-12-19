from HelpTools.InputValidate import clsInputValidate
from HelpTools.Global import clsGlobal
from HelpTools.Screen import clsScreen

from Services.clsProjectSer import clsProjectSer


class clsAddProjectScreen:

    @staticmethod
    def ShowAddProjectScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Add Project")

        try:
            name = clsInputValidate.Read_String("Enter Project Name : ")
            description = input("Enter Project Description : ").strip()

            try:
                NewProject = clsProjectSer.Add_Project(
                    name,
                    description,
                    clsGlobal.CurrentUser.Id
                )
                print("Added:", NewProject)

            except ValueError as Error:
                print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
