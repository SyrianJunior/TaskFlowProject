import json
from pathlib import Path

from Models.clsUser import clsUser


FILE_PATH = Path(__file__).resolve().parent.parent / "Storage" / "Users.json"


class clsUserRes:

    # ---------- Get All Data ----------

    @staticmethod
    def Get_All_Data():

        try:
            with open(FILE_PATH, "r", encoding="utf-8") as UsersData:
                return json.load(UsersData)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            raise SystemExit("Users.json is damaged!")

    # ---------- Save Data ----------

    @staticmethod
    def Save_Data(Data):

        with open(FILE_PATH, "w", encoding="utf-8") as UsersData:
            json.dump(Data, UsersData, indent=4, ensure_ascii=False)

    # ---------- Object to Dictionary ----------

    @staticmethod
    def Obj_To_Dict(obj: clsUser) -> dict:

        return {
            "ID": obj.Id,
            "FirstName": obj.FirstName,
            "LastName": obj.LastName,
            "Gmail": obj.Gmail,
            "PassWord": obj.PassWord,
            "Role": obj.Role,
            "CreatedAt": obj.CreatedAt,
            "UpdatedAt": obj.UpdatedAt
        }

    # ---------- Dictionary to Object ----------

    @staticmethod
    def Dict_To_Obj(Data: dict) -> clsUser:

        return clsUser(
            Id=Data["ID"],
            FirstName=Data["FirstName"],
            LastName=Data["LastName"],
            Gmail=Data["Gmail"],
            PassWord=Data["PassWord"],
            Role=Data.get("Role", "User"),
            CreatedAt=Data.get("CreatedAt"),
            UpdatedAt=Data.get("UpdatedAt")
        )

    # ---------- Dictionary List to Object List ----------

    @staticmethod
    def Dict_List_To_Obj_List(Data: list) -> list[clsUser]:

        return [clsUserRes.Dict_To_Obj(User) for User in Data]

    # ---------- Get All As Objects ----------

    @staticmethod
    def Get_All() -> list[clsUser]:

        return clsUserRes.Dict_List_To_Obj_List(clsUserRes.Get_All_Data())

    # ---------- Find / Exists ----------

    @staticmethod
    def Find_By_Id(Id):

        for User in clsUserRes.Get_All_Data():
            if User["ID"] == Id:
                return clsUserRes.Dict_To_Obj(User)
        return None

    @staticmethod
    def Find_By_Gmail(Gmail):

        Gmail = Gmail.strip().lower()
        for User in clsUserRes.Get_All_Data():
            if User["Gmail"].lower() == Gmail:
                return clsUserRes.Dict_To_Obj(User)
        return None

    @staticmethod
    def Is_Exist_By_Id(Id):
        return clsUserRes.Find_By_Id(Id) is not None

    @staticmethod
    def Is_Exist_By_Gmail(Gmail):
        return clsUserRes.Find_By_Gmail(Gmail) is not None


    # ---------- Add / Update / Delete ----------

    @staticmethod
    def Add(User: clsUser) -> None:

        Data = clsUserRes.Get_All_Data()
        Data.append(clsUserRes.Obj_To_Dict(User))
        clsUserRes.Save_Data(Data)

    @staticmethod
    def Update(User: clsUser) -> bool:

        Data = clsUserRes.Get_All_Data()

        for Index, Row in enumerate(Data):
            if Row["ID"] == User.Id:
                Data[Index] = clsUserRes.Obj_To_Dict(User)
                clsUserRes.Save_Data(Data)
                return True

        return False

    @staticmethod
    def Delete(Id) -> bool:

        Data = clsUserRes.Get_All_Data()
        NewData = [Row for Row in Data if Row["ID"] != Id]

        if len(NewData) == len(Data):
            return False

        clsUserRes.Save_Data(NewData)
        return True