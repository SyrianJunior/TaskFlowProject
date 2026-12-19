class clsTask:

    def __init__(self, Id, ProjectId, Title, Done=False, CreatedAt=None):

        self.__Id = Id
        self.__ProjectId = ProjectId
        self.Title = Title
        self.Done = Done
        self.__CreatedAt = CreatedAt

    @property
    def Id(self):
        return self.__Id

    @property
    def ProjectId(self):
        return self.__ProjectId

    @property
    def CreatedAt(self):
        return self.__CreatedAt

    def Mark_Done(self) -> None:
        self.Done = True

    def Mark_Undone(self) -> None:
        self.Done = False

    def __str__(self):
        Status = "Done" if self.Done else "Not done"
        return f"Task [{self.Id}] {self.Title} | {Status}"
