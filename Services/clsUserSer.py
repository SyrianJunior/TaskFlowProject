# --- imports ---

from Models.clsUser import clsUser
from Repositories.clsUserRes import clsUserRes
from Repositories.clsProjectRes import clsProjectRes
from Repositories.clsTaskRes import clsTaskRes
from HelpTools.InputValidate import clsInputValidate

from datetime import datetime

# --- --- --- ---

class clsUserSer :

    @staticmethod
    def Get_All() :
        return clsUserRes.Get_All()

    @staticmethod
    def Find_By_Id(Id):
        return clsUserRes.Find_By_Id(Id.strip().upper())

    @staticmethod
    def Find_By_Gmail(Gmail):
        return clsUserRes.Find_By_Gmail(Gmail)

    @staticmethod
    def Get_Id():

        Users = clsUserRes.Get_All_Data()

        MaxId = 0

        for User in Users:

            UserId = User["ID"]

            Letter = UserId[0]
            Number = int(UserId[1:])

            CurrentId = (ord(Letter) - ord("A")) * 9999 + Number

            MaxId = max(MaxId, CurrentId)

        NextId = MaxId + 1

        if NextId > 26 * 9999:
            raise ValueError("All IDs have been exhausted!")

        LetterIndex, Number = divmod(NextId - 1, 9999)

        Letter = chr(ord("A") + LetterIndex)

        return f"{Letter}{Number + 1:04d}"

    @staticmethod
    def Is_Exist_By_Gmail( Gmail ) :
        return clsUserRes.Is_Exist_By_Gmail( Gmail )
    @staticmethod
    def Is_Exist_By_Id( Id ) :
        return clsUserRes.Is_Exist_By_Id( Id )

    @staticmethod
    def Update( User:clsUser , firstname = "" , lastname = "" , gmail = "" , password = "" ) -> clsUser :

        gmail = gmail.strip()

        if gmail != "" :
            if not clsInputValidate.Is_Valid_Gmail( gmail ) :
                raise ValueError( "Invalid Gmail!" )

            Owner = clsUserRes.Find_By_Gmail( gmail )
            if Owner is not None and Owner.Id != User.Id :
                raise ValueError( "The Gmail is already used!" )

        if password != "" and not clsInputValidate.Is_Valid_Password( password ) :
            raise ValueError( "Weak password!" )

        if firstname != "" : User.FirstName = firstname
        if lastname != "" : User.LastName = lastname
        if gmail != "" : User.Gmail = gmail
        if password != "" : User.PassWord = password
        User.UpdatedAt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if not clsUserRes.Update( User ) :
            raise ValueError( "User not found!" )

        return User

    @staticmethod
    def _Create_User( firstname , lastname , gmail , password , role ) -> clsUser :

        Now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        Updated_At = ""
        Id = clsUserSer.Get_Id()
        New_User = clsUser( Id , firstname , lastname , gmail , password , role , Now , Updated_At )
        clsUserRes.Add( New_User )
        return New_User

    @staticmethod
    def Add_User( firstname , lastname , gmail , password ) :
        return clsUserSer._Create_User( firstname , lastname , gmail , password , "User" )

    # ---------- First Run ----------

    @staticmethod
    def Has_Users() -> bool :
        return len( clsUserRes.Get_All_Data() ) > 0

    @staticmethod
    def Create_First_Admin( firstname , lastname , gmail , password ) -> clsUser :

        if clsUserSer.Has_Users() :
            raise ValueError( "Setup is already done!" )

        if not clsInputValidate.Is_Valid_Gmail( gmail ) :
            raise ValueError( "Invalid Gmail!" )

        if not clsInputValidate.Is_Valid_Password( password ) :
            raise ValueError( "Weak password!" )

        return clsUserSer._Create_User( firstname , lastname , gmail , password , "Admin" )

    # ---------- Profile ( a user edits his own data ) ----------

    @staticmethod
    def Update_Profile( user_id , firstname = "" , lastname = "" , gmail = "" , new_password = "" , current_password = "" ) -> clsUser :

        User = clsUserRes.Find_By_Id( user_id )

        if User is None :
            raise ValueError( "User not found!" )

        if new_password != "" and not clsUserSer.Check_Password( User , current_password ) :
            raise ValueError( "Current password is wrong!" )

        return clsUserSer.Update( User , firstname , lastname , gmail , new_password )

    @staticmethod
    def Get_Owned_Data_Count( Id ) :
        """Returns ( number of projects , number of tasks ) owned by the user."""

        Projects = clsProjectRes.Find_By_Owner( Id )
        TasksCount = sum( len( clsTaskRes.Find_By_Project( P.Id ) ) for P in Projects )

        return len( Projects ) , TasksCount

    @staticmethod
    def Delete( Id , requester_id ) -> None :

        if Id == requester_id :
            raise ValueError( "You can not delete your own account!" )

        if not clsUserRes.Is_Exist_By_Id( Id ) :
            raise ValueError( "User not found!" )

        # The user's projects and their tasks are deleted with him
        for Project in clsProjectRes.Find_By_Owner( Id ) :
            clsTaskRes.Delete_By_Project( Project.Id )
            clsProjectRes.Delete( Project.Id )

        clsUserRes.Delete( Id )

    @staticmethod
    def Check_Password( User:clsUser , password ) -> bool :
        return User.PassWord == password

    @staticmethod
    def Login( gmail , password ) -> clsUser :

        User = clsUserRes.Find_By_Gmail( gmail )

        if User is None or not clsUserSer.Check_Password( User , password ) :
            raise ValueError( "Invalid gmail or password!" )
        return User

    @staticmethod
    def Set_Role( user_id , requester_id , role ) -> clsUser :

        Requester = clsUserRes.Find_By_Id( requester_id )

        if Requester is None or Requester.Role != "Admin" :
            raise ValueError( "Only an Admin can change roles!" )

        if role not in ( "Admin" , "User" ) :
            raise ValueError( "Invalid role!" )

        User = clsUserRes.Find_By_Id( user_id )

        if User is None :
            raise ValueError( "User not found!" )

        if User.Id == requester_id and role != "Admin" :
            raise ValueError( "You can not remove your own Admin role!" )

        User.Role = role
        User.UpdatedAt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        clsUserRes.Update( User )
        return User
