import json
from pathlib import Path

from Models.clsTask import clsTask


FILE_PATH = Path(__file__).resolve().parent.parent / "Storage" / "Tasks.json"


class clsTaskRes:

    # ---------- Get All Data ----------

    @staticmethod
    def Get_All_Data() -> list[dict]:

        try:
            with open(FILE_PATH, "r") as TasksData:
                return json.load(TasksData)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            raise ValueError("Tasks.json is damaged!")

    # ---------- Save Data ----------

    @staticmethod
    def Save_Data(Data: list[dict]) -> None:

        with open(FILE_PATH, "w") as TasksData:
            json.dump(Data, TasksData, indent=4)

    # ---------- Object to Dictionary ----------

    @staticmethod
    def Obj_To_Dict(Task: clsTask) -> dict:

        return {
            "ID": Task.Id,
            "ProjectId": Task.ProjectId,
            "Title": Task.Title,
            "Done": Task.Done,
            "CreatedAt": Task.CreatedAt
        }

    # ---------- Dictionary to Object ----------

    @staticmethod
    def Dict_To_Obj(Data: dict) -> clsTask:

        return clsTask(
            Id=Data["ID"],
            ProjectId=Data["ProjectId"],
            Title=Data["Title"],
            Done=Data.get("Done", False),
            CreatedAt=Data.get("CreatedAt")
        )

    # ---------- Get All As Objects ----------

    @staticmethod
    def Get_All() -> list[clsTask]:

        return [clsTaskRes.Dict_To_Obj(Row) for Row in clsTaskRes.Get_All_Data()]

    # ---------- Find / Exists ----------

    @staticmethod
    def Find_By_Id(Id: str) -> clsTask | None:

        for Row in clsTaskRes.Get_All_Data():
            if Row.get("ID") == Id:
                return clsTaskRes.Dict_To_Obj(Row)

        return None

    @staticmethod
    def Find_By_Project(ProjectId: str) -> list[clsTask]:

        return [
            clsTaskRes.Dict_To_Obj(Row)
            for Row in clsTaskRes.Get_All_Data()
            if Row.get("ProjectId") == ProjectId
        ]

    @staticmethod
    def Is_Exist_By_Id(Id: str) -> bool:

        return clsTaskRes.Find_By_Id(Id) is not None

    # ---------- Add / Update / Delete ----------

    @staticmethod
    def Add(Task: clsTask) -> None:

        Data = clsTaskRes.Get_All_Data()
        Data.append(clsTaskRes.Obj_To_Dict(Task))
        clsTaskRes.Save_Data(Data)

    @staticmethod
    def Update(Task: clsTask) -> bool:

        Data = clsTaskRes.Get_All_Data()

        for Index, Row in enumerate(Data):
            if Row.get("ID") == Task.Id:
                Data[Index] = clsTaskRes.Obj_To_Dict(Task)
                clsTaskRes.Save_Data(Data)
                return True

        return False

    @staticmethod
    def Delete(Id: str) -> bool:

        Data = clsTaskRes.Get_All_Data()
        NewData = [Row for Row in Data if Row.get("ID") != Id]

        if len(NewData) == len(Data):
            return False

        clsTaskRes.Save_Data(NewData)
        return True

    @staticmethod
    def Delete_By_Project(ProjectId: str) -> int:
        """Deletes every task of a project and returns how many were deleted."""

        Data = clsTaskRes.Get_All_Data()
        NewData = [Row for Row in Data if Row.get("ProjectId") != ProjectId]

        Deleted = len(Data) - len(NewData)

        if Deleted > 0:
            clsTaskRes.Save_Data(NewData)

        return Deleted
