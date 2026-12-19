from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsProjectSer import clsProjectSer

from Screens.Projects.UpdateProjectScreen import clsUpdateProjectScreen
from Screens.Projects.DeleteProjectScreen import clsDeleteProjectScreen


class clsProjectMenuScreen:

    @staticmethod
    def ShowProjectMenuScreen(ProjectId):

        while True:
            Project = clsProjectSer.Find_By_Id(ProjectId)

            # The project was deleted
            if Project is None:
                return

            clsScreen.Clear_Screen()
            clsScreen._Print_Title("Project Menu", f"{Project.Name} [{Project.Id}]")

            print("\n1) Update")
            print("2) Delete Project")
            print("0) Back")

            Choice = clsInputValidate.Read_Num_Between(0, 2, "Choose : ")

            if Choice == 0:
                return
            elif Choice == 1:
                clsUpdateProjectScreen.ShowUpdateProjectScreen(ProjectId)
            elif Choice == 2:
                clsDeleteProjectScreen.ShowDeleteProjectScreen(ProjectId)
