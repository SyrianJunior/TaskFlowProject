class clsProject:

    def __init__(self, Id, Name, Description, CreatedBy, CreatedAt=None):

        self.__Id = Id
        self.Name = Name
        self.Description = Description
        self.__CreatedBy = CreatedBy
        self.__CreatedAt = CreatedAt

    # ---------- Read only ----------

    @property
    def Id(self):
        return self.__Id

    @property
    def CreatedBy(self):
        return self.__CreatedBy

    @property
    def CreatedAt(self):
        return self.__CreatedAt

    # -----------------------------------------------------

    def __str__(self):
        return (
            f"Project [{self.Id}] {self.Name} | "
            f"Created At : {self.CreatedAt}"
        )
