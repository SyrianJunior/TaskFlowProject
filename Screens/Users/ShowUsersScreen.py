from HelpTools.Screen import clsScreen
from Services.clsUserSer import clsUserSer


class clsShowUsersScreen:

    @staticmethod
    def ShowUsersScreen():
        clsScreen.Clear_Screen()
        clsScreen._Print_Title("All Users")

        try:
            Users = clsUserSer.Get_All()

            if not Users:
                print("\nThere are no users.")
                return

            for Index, User in enumerate(Users, start=1):
                print(f"\n{Index}) {User.Full_Name()} ({User.Role})")
                print(f"   ID    : {User.Id}")
                print(f"   Gmail : {User.Gmail}")

            print(f"\nTotal : {len(Users)} user(s)")

        except ValueError as Error:
            print(Error)

        finally:
            clsScreen.Press_Enter_To_Return()
