# --- imports ---

from Models.clsProject import clsProject
from Repositories.clsProjectRes import clsProjectRes
from Repositories.clsTaskRes import clsTaskRes

from datetime import datetime

# --- --- --- ---

MAX_NUMBER = 99999      # Biggest number after the letter ( 5 digits )

class clsProjectSer :

    # ---------- Id ----------

    @staticmethod
    def Get_Id() :

        Projects = clsProjectRes.Get_All()

        MaxId = 0

        for Project in Projects :

            ProjectId = Project.Id

            Letter = ProjectId[0]
            Number = int( ProjectId[1:] )

            CurrentId = ( ord( Letter ) - ord( "A" ) ) * MAX_NUMBER + Number

            MaxId = max( MaxId , CurrentId )

        NextId = MaxId + 1

        if NextId > 26 * MAX_NUMBER :
            raise ValueError( "All IDs have been exhausted!" )

        LetterIndex , Number = divmod( NextId - 1 , MAX_NUMBER )

        Letter = chr( ord( "A" ) + LetterIndex )

        return f"{Letter}{Number + 1:05d}"

    # ---------- Find ----------

    @staticmethod
    def Find_By_Id( Id ) :
        return clsProjectRes.Find_By_Id( Id.strip().upper() )

    @staticmethod
    def Is_Exist_By_Id( Id ) :
        return clsProjectRes.Is_Exist_By_Id( Id.strip().upper() )

    @staticmethod
    def Get_All() :
        return clsProjectRes.Get_All()

    @staticmethod
    def Get_User_Projects( UserId ) :
        return clsProjectRes.Find_By_Owner( UserId )

    # ---------- Owner Check ( Only the owner can edit his project ) ----------

    @staticmethod
    def Get_Owned_Project( project_id , requester_id ) -> clsProject :

        Project = clsProjectSer.Find_By_Id( project_id )

        if Project is None :
            raise ValueError( "Project not found!" )

        if Project.CreatedBy != requester_id :
            raise ValueError( "Only the project owner can do this!" )

        return Project

    # ---------- Add ----------

    @staticmethod
    def Add_Project( name , description , created_by ) -> clsProject :

        name = name.strip()

        if name == "" :
            raise ValueError( "Project name can not be empty!" )

        Now = datetime.now().strftime( "%Y-%m-%d %H:%M:%S" )
        New_Project = clsProject( clsProjectSer.Get_Id() , name , description , created_by , Now )

        clsProjectRes.Add( New_Project )
        return New_Project

    # ---------- Update ----------

    @staticmethod
    def Update( project_id , requester_id , name = "" , description = "" ) -> clsProject :

        Project = clsProjectSer.Get_Owned_Project( project_id , requester_id )

        name = name.strip()

        if name != "" : Project.Name = name
        if description != "" : Project.Description = description

        if not clsProjectRes.Update( Project ) :
            raise ValueError( "Project not found!" )

        return Project

    # ---------- Delete ----------

    @staticmethod
    def Delete( project_id , requester_id ) -> None :

        Project = clsProjectSer.Get_Owned_Project( project_id , requester_id )

        if not clsProjectRes.Delete( Project.Id ) :
            raise ValueError( "Project not found!" )

        # A deleted project takes its tasks with it
        clsTaskRes.Delete_By_Project( Project.Id )

    # ---------- Search ( inside the projects of the requester ) ----------

    @staticmethod
    def Search( requester_id , text ) -> list[clsProject] :

        text = text.strip().lower()

        if text == "" :
            raise ValueError( "Search text can not be empty!" )

        return [ P for P in clsProjectSer.Get_User_Projects( requester_id ) if text in P.Name.lower() ]
