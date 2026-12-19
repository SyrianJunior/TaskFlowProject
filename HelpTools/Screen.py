import os


class clsScreen:

    @staticmethod
    def Clear_Screen():
        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def Press_Enter_To_Return(Message="Press Enter to return..."):
        input(f"\n{Message}")

    @staticmethod
    def _Print_Title(Title, SubTitle=""):
        print("\n" + "=" * 40)
        print(Title.center(40))

        if SubTitle != "":
            print(SubTitle.center(40))

        print("=" * 40)
