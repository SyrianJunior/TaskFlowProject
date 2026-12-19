import json
from pathlib import Path

from Models.clsProject import clsProject


FILE_PATH = Path(__file__).resolve().parent.parent / "Storage" / "Projects.json"


class clsProjectRes:

    # ---------- Get All Data ----------

    @staticmethod
    def Get_All_Data() -> list[dict]:
        try:
            with open(FILE_PATH, "r", encoding="utf-8") as ProjectsData:
                Data = json.load(ProjectsData)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError as Error:
            raise ValueError("Projects.json is damaged or contains invalid JSON!") from Error

        if not isinstance(Data, list):
            raise ValueError("Projects.json must contain a JSON list!")

        if not all(isinstance(Row, dict) for Row in Data):
            raise ValueError("Every project in Projects.json must be a JSON object!")

        return Data

    # ---------- Save Data ----------

    @staticmethod
    def Save_Data(Data: list[dict]) -> None:
        if not isinstance(Data, list):
            raise TypeError("Projects data must be a list!")

        FILE_PATH.parent.mkdir(parents=True, exist_ok=True)

        with open(FILE_PATH, "w", encoding="utf-8") as ProjectsData:
            json.dump(Data, ProjectsData, indent=4, ensure_ascii=False)

    # ---------- Object to Dictionary ----------

    @staticmethod
    def Obj_To_Dict(Project: clsProject) -> dict:
        return {
            "ID": Project.Id,
            "Name": Project.Name,
            "Description": Project.Description,
            "CreatedBy": Project.CreatedBy,
            "CreatedAt": Project.CreatedAt
        }

    # ---------- Dictionary to Object ----------

    @staticmethod
    def Dict_To_Obj(Data: dict) -> clsProject:
        return clsProject(
            Id=Data["ID"],
            Name=Data["Name"],
            Description=Data["Description"],
            CreatedBy=Data["CreatedBy"],
            CreatedAt=Data.get("CreatedAt")
        )

    # ---------- Dictionary List to Object List ----------

    @staticmethod
    def Dict_List_To_Obj_List(Data: list[dict]) -> list[clsProject]:
        return [clsProjectRes.Dict_To_Obj(Row) for Row in Data]

    # ---------- Get All As Objects ----------

    @staticmethod
    def Get_All() -> list[clsProject]:
        return clsProjectRes.Dict_List_To_Obj_List(clsProjectRes.Get_All_Data())

    # ---------- Find / Exists ----------

    @staticmethod
    def Find_By_Id(Id: str) -> clsProject | None:
        for Row in clsProjectRes.Get_All_Data():
            if Row.get("ID") == Id:
                return clsProjectRes.Dict_To_Obj(Row)

        return None

    @staticmethod
    def Find_By_Owner(UserId: str) -> list[clsProject]:
        return [
            clsProjectRes.Dict_To_Obj(Row)
            for Row in clsProjectRes.Get_All_Data()
            if Row.get("CreatedBy") == UserId
        ]

    @staticmethod
    def Is_Exist_By_Id(Id: str) -> bool:
        return any(
            Row.get("ID") == Id
            for Row in clsProjectRes.Get_All_Data()
        )

    # ---------- Add / Update / Delete ----------

    @staticmethod
    def Add(Project: clsProject) -> None:
        Data = clsProjectRes.Get_All_Data()

        if any(Row.get("ID") == Project.Id for Row in Data):
            raise ValueError("Project ID already exists!")

        Data.append(clsProjectRes.Obj_To_Dict(Project))
        clsProjectRes.Save_Data(Data)

    @staticmethod
    def Update(Project: clsProject) -> bool:
        Data = clsProjectRes.Get_All_Data()

        for Index, Row in enumerate(Data):
            if Row.get("ID") == Project.Id:
                Data[Index] = clsProjectRes.Obj_To_Dict(Project)
                clsProjectRes.Save_Data(Data)
                return True

        return False

    @staticmethod
    def Delete(Id: str) -> bool:
        Data = clsProjectRes.Get_All_Data()
        NewData = [Row for Row in Data if Row.get("ID") != Id]

        if len(NewData) == len(Data):
            return False

        clsProjectRes.Save_Data(NewData)
        return True
