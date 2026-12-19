# --- --- --- imports --- --- ---

import re
from getpass import getpass

# -------------------------------


class clsInputValidate :

    # ---------- Patterns ----------

    # Gmail : 6-30 chars before @ , letters / digits / dots only ,
    #         must start and end with a letter or digit , no ".." in a row
    __GmailPattern = re.compile( r"^(?!.*\.\.)[a-z0-9][a-z0-9.]{4,28}[a-z0-9]@gmail\.com$" )

    # ---------- Checks (return True / False , no input / print) ----------

    @staticmethod
    def Is_Valid_Gmail( Gmail ) :

        if not isinstance( Gmail , str ) :
            return False

        return clsInputValidate.__GmailPattern.match( Gmail.strip().lower() ) is not None

    @staticmethod
    def Is_Valid_Password( Password , MinLength = 8 ) :
        """At least MinLength chars , with an upper case , a lower case , a digit and no spaces."""

        if not isinstance( Password , str ) :
            return False

        return (
            len( Password ) >= MinLength
            and " " not in Password
            and any( c.isupper() for c in Password )
            and any( c.islower() for c in Password )
            and any( c.isdigit() for c in Password )
        )

    @staticmethod
    def Is_Number( Text ) :

        try :
            int( Text )
            return True
        except ( ValueError , TypeError ) :
            return False

    @staticmethod
    def Is_Number_Between( n , left , right ) :
        return min( left , right ) <= n <= max( left , right )

    # ---------- Reads (loop until the input is valid) ----------

    @staticmethod
    def Read_Number( prompt = "" ) :

        if prompt == "" :
            prompt = "Enter Number : "

        while True :
            n = input( prompt )
            try :
                return int( n )
            except ValueError :
                print( f"\"{n}\" Is Not Number!" )

    @staticmethod
    def Read_Float( prompt = "" ) :

        if prompt == "" :
            prompt = "Enter Number : "

        while True :
            n = input( prompt )
            try :
                return float( n )
            except ValueError :
                print( f"\"{n}\" Is Not Number!" )

    @staticmethod
    def Read_Num_Between( left , right , prompt = "" ) :

        l = min( left , right )
        r = max( left , right )

        if prompt == "" :
            prompt = f"Enter Number in Range [{l},{r}] : "

        while True :
            n = input( prompt )
            try :
                n = int( n )
                if l <= n <= r :
                    return n
                else :
                    print( "Out Of Range!" )
            except ValueError :
                print( f"\"{n}\" Is Not Number!" )

    @staticmethod
    def Read_String( prompt = "" , AllowEmpty = False ) :

        if prompt == "" :
            prompt = "Enter Text : "

        while True :
            s = input( prompt ).strip()

            if s != "" or AllowEmpty :
                return s

            print( "Input Can Not Be Empty!" )

    @staticmethod
    def Read_Yes_No( prompt = "" ) :
        """Returns True for y / yes and False for n / no."""

        if prompt == "" :
            prompt = "Are you sure? (y/n) : "

        while True :
            a = input( prompt ).strip().lower()

            if a in ( "y" , "yes" ) :
                return True

            if a in ( "n" , "no" ) :
                return False

            print( "Please Enter y or n!" )

    @staticmethod
    def Read_Gmail( prompt = "" ) :

        if prompt == "" :
            prompt = "gmail : "

        while True :
            g = input( prompt ).strip()

            if clsInputValidate.Is_Valid_Gmail( g ) :
                return g

            print( "Invalid Gmail! Example : name123@gmail.com" )

    @staticmethod
    def Read_Password( prompt = "" , Hidden = False ) :
        """Hidden = True hides the typing (does not work inside some IDE consoles)."""

        if prompt == "" :
            prompt = "password : "

        while True :
            p = getpass( prompt ) if Hidden else input( prompt )

            if clsInputValidate.Is_Valid_Password( p ) :
                return p

            print( "Weak Password! Use at least 8 characters with an upper case letter ,"
                   " a lower case letter and a digit (no spaces)." )