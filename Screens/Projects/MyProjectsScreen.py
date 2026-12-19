from HelpTools.Global import clsGlobal
from HelpTools.Screen import clsScreen

from Services.clsProjectSer import clsProjectSer
from Services.clsTaskSer import clsTaskSer


class clsMyProjectsScreen:

    @staticmethod
    def ShowMyProjectsScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("My Projects")

        try:
            UserId = clsGlobal.CurrentUser.Id
            Projects = clsProjectSer.Get_User_Projects(UserId)

            if not Projects:
                print("\nYou don't have any projects yet.")
            else:
                for Index, Project in enumerate(Projects, start=1):
                    Done, Total = clsTaskSer.Get_Progress(Project.Id, UserId)
                    Progress = f"{Done} / {Total} done" if Total > 0 else "no tasks yet"

                    print(f"\n{Index}) {Project.Name}")
                    print(f"   ID          : {Project.Id}")
                    print(f"   Description : {Project.Description}")
                    print(f"   Tasks       : {Progress}")

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
