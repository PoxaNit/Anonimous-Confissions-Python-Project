import sys
import os
from dotenv import dotenv_values

num_arguments = len(sys.argv)

def showHelp ():

    print("some help soon...")



def manageDatabase (command):

    match command:

        case "reset":

          os.system("""
              cd database/seeders

              python3 dropTables.py

              python3 createTables.py

              python3 insertData.py

          """)

        case _:

          showHelp()


def main ():

    config = dotenv_values(".env")

    root_path = config["root_path"]

    cwd = os.getcwd()

    if root_path != cwd:

        error_message = "Go to root directory and try again!"

        print(error_message)

        sys.exit(1)


    if num_arguments < 2:

        showHelp()

        sys.exit(1)

    match sys.argv[1]:

      case "serve":

        os.system("flask --app server.py run --debug")

      case "database":

        if num_arguments < 3:

            showHelp()

            sys.exit(1)

        manageDatabase(sys.argv[2]) # Pass the command

      case _:

        showHelp()








if __name__ == "__main__":
    main()
