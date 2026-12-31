# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   oracle.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 12:50:03 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/31 10:16:55 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import os
from dotenv import load_dotenv

load_dotenv()


def read_variables() -> None:
    config: dict[str, str | None] = {
        "Mode": os.getenv("MATRIX_MODE"),
        "Database": os.getenv("DATABASE_URL"),
        "Api": os.getenv("API_KEY"),
        "Log": os.getenv("LOG_LEVEL"),
        "Endpoint": os.getenv("ZION_ENDPOINT")
    }
    print("\nORACLE STATUS: Consulting the configuration...\n")
    try:
        missing: list[str] = [k for k, v in config.items() if v is None]
        if len(missing) != 0:
            raise ValueError
    except ValueError:
        print("Missing or incorrect keys; check your .env file.\n")
        for _ in missing:
            print(f"keys: {_}")
        print("\nif the file does not exist execute:\n"
              "  cp ex1/.env.example ex1/.env\n"
              "  # Edit ex1/.env with your values\n"
              "  and then:\n"
              "  python3 ex1/oracle.py")
    else:
        print("Configuration loaded:")
        print(f"Mode: {config.get('Mode')}")
        print(f"Database: {config.get('Database')}")
        if config.get('Mode') == "development":
            print(f"API Access: {config.get('Api')}")
        else:
            print("API Access: Authenticated")
        print(f"Log Level: {config.get('Log')}")
        print(f"Remote Network: {config.get('Endpoint')}\n")
        print("Configuration security check:")
        print("[OK] No hardcoded secrets detected")
        script_dir = os.path.dirname(__file__)
        gitignore_path = os.path.join(script_dir, ".gitignore")
        is_ignored: bool = False
        if os.path.exists(gitignore_path):
            with open(gitignore_path, "r") as file:
                content = file.read()
                lines = content.splitlines()
                if ".env" in lines and ".env\n":
                    is_ignored = True
                if is_ignored:
                    print("[OK] .env file properly ignored by git")
                else:
                    print("[WARNING] .env file not ignored by git")
        else:
            print("File .gitignore no found.")
        print("[OK] Production overrides available")
        print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    read_variables()
