# --- imports ---

from Models.clsTask import clsTask
from Repositories.clsTaskRes import clsTaskRes
from Services.clsProjectSer import clsProjectSer

from datetime import datetime

# --- --- --- ---

MAX_NUMBER = 99999      # Biggest number after the letter ( 5 digits )

class clsTaskSer :

    # ---------- Id ----------

    @staticmethod
    def Get_Id() :

        Tasks = clsTaskRes.Get_All()

        MaxId = 0

        for Task in Tasks :

            TaskId = Task.Id

            Letter = TaskId[0]
            Number = int( TaskId[1:] )

            CurrentId = ( ord( Letter ) - ord( "A" ) ) * MAX_NUMBER + Number

            MaxId = max( MaxId , CurrentId )

        NextId = MaxId + 1

        if NextId > 26 * MAX_NUMBER :
            raise ValueError( "All IDs have been exhausted!" )

        LetterIndex , Number = divmod( NextId - 1 , MAX_NUMBER )

        Letter = chr( ord( "A" ) + LetterIndex )

        return f"{Letter}{Number + 1:05d}"

    # ---------- Owner Check ( The task belongs to a project of the requester ) ----------

    @staticmethod
    def Get_Owned_Task( task_id , requester_id ) -> clsTask :

        Task = clsTaskRes.Find_By_Id( task_id.strip().upper() )

        if Task is None :
            raise ValueError( "Task not found!" )

        # Raises ValueError if the project is not found or is not owned by the requester
        clsProjectSer.Get_Owned_Project( Task.ProjectId , requester_id )

        return Task

    # ---------- Get ----------

    @staticmethod
    def Get_Project_Tasks( project_id , requester_id ) -> list[clsTask] :

        Project = clsProjectSer.Get_Owned_Project( project_id , requester_id )

        return clsTaskRes.Find_By_Project( Project.Id )

    @staticmethod
    def Get_Progress( project_id , requester_id ) -> tuple[int , int] :
        """Returns ( done tasks , all tasks ) of a project."""

        Tasks = clsTaskSer.Get_Project_Tasks( project_id , requester_id )

        return sum( 1 for T in Tasks if T.Done ) , len( Tasks )

    # ---------- Add ----------

    @staticmethod
    def Add_Task( project_id , requester_id , title ) -> clsTask :

        Project = clsProjectSer.Get_Owned_Project( project_id , requester_id )

        title = title.strip()

        if title == "" :
            raise ValueError( "Task title can not be empty!" )

        Now = datetime.now().strftime( "%Y-%m-%d %H:%M:%S" )
        New_Task = clsTask( clsTaskSer.Get_Id() , Project.Id , title , False , Now )

        clsTaskRes.Add( New_Task )
        return New_Task

    # ---------- Update ----------

    @staticmethod
    def Update_Title( task_id , requester_id , title ) -> clsTask :

        Task = clsTaskSer.Get_Owned_Task( task_id , requester_id )

        title = title.strip()

        if title == "" :
            raise ValueError( "Task title can not be empty!" )

        Task.Title = title

        if not clsTaskRes.Update( Task ) :
            raise ValueError( "Task not found!" )

        return Task

    @staticmethod
    def Set_Done( task_id , requester_id , done : bool ) -> clsTask :

        Task = clsTaskSer.Get_Owned_Task( task_id , requester_id )

        if done :
            Task.Mark_Done()
        else :
            Task.Mark_Undone()

        if not clsTaskRes.Update( Task ) :
            raise ValueError( "Task not found!" )

        return Task

    # ---------- Delete ----------

    @staticmethod
    def Delete( task_id , requester_id ) -> None :

        Task = clsTaskSer.Get_Owned_Task( task_id , requester_id )

        if not clsTaskRes.Delete( Task.Id ) :
            raise ValueError( "Task not found!" )

    # ---------- Search ( inside the tasks of all the projects of the requester ) ----------

    @staticmethod
    def Search( requester_id , text ) -> list[tuple] :
        """Returns a list of ( project , task ) pairs."""

        text = text.strip().lower()

        if text == "" :
            raise ValueError( "Search text can not be empty!" )

        Result = []

        for Project in clsProjectSer.Get_User_Projects( requester_id ) :
            for Task in clsTaskRes.Find_By_Project( Project.Id ) :
                if text in Task.Title.lower() :
                    Result.append( ( Project , Task ) )

        return Result
