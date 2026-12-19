from HelpTools.Global import clsGlobal
from HelpTools.InputValidate import clsInputValidate
from HelpTools.Screen import clsScreen

from Services.clsProjectSer import clsProjectSer
from Services.clsTaskSer import clsTaskSer


class clsSearchProjectsScreen:

    @staticmethod
    def ShowSearchProjectsScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("Search Projects")

        UserId = clsGlobal.CurrentUser.Id

        try:
            Text = clsInputValidate.Read_String("Project name contains : ")

            Projects = clsProjectSer.Search(UserId, Text)

            if not Projects:
                print("\nNo projects found.")
                return

            for Index, Project in enumerate(Projects, start=1):
                Done, Total = clsTaskSer.Get_Progress(Project.Id, UserId)
                Progress = f"{Done} / {Total} done" if Total > 0 else "no tasks yet"

                print(f"\n{Index}) {Project.Name}")
                print(f"   ID          : {Project.Id}")
                print(f"   Description : {Project.Description}")
                print(f"   Tasks       : {Progress}")

            print(f"\nFound : {len(Projects)} project(s)")

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
