class clsUser:


    def __init__(self, Id, FirstName, LastName, Gmail, PassWord,
                 Role="User", CreatedAt=None, UpdatedAt=None):

        self.__Id = Id
        self.FirstName = FirstName
        self.LastName = LastName
        self.Gmail = Gmail
        self.PassWord = PassWord
        self.__Role = Role
        self.__CreatedAt = CreatedAt
        self.UpdatedAt = UpdatedAt
    # ---------- Read only ----------

    @property
    def Id(self):
        return self.__Id

    @property
    def Role(self):
        return self.__Role

    @Role.setter
    def Role(self, Value):
        self.__Role = Value

    @property
    def CreatedAt(self):
        return self.__CreatedAt

    # -----------------------------------------------------

    def Full_Name(self):
        return f"{self.FirstName} {self.LastName}"

    def __str__(self):
        return (
            f"User ({self.Full_Name()}) With ID : ({self.Id}), "
            f"Gmail : ({self.Gmail}), Role : ({self.Role}), Created At : {self.CreatedAt}"
        )
