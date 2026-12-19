# --- imports --- :

from HelpTools.Global import clsGlobal

from Screens.SetupScreen import clsSetupScreen
from Screens.LoginScreen import clsLoginScreen
from Screens.MainScreen import clsMainScreen

# --- --- --- --- 

def main():

    # The first run : there are no users yet
    if not clsSetupScreen.ShowSetupScreenIfNeeded() :
        return

    while True :

        if not clsLoginScreen.ShowLoginScreen() :
            break

        clsMainScreen.ShowMainScreen()

        clsGlobal.CurrentUser = None


if __name__ == '__main__' :
    main()
