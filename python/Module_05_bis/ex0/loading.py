# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   loading.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/28 20:05:50 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/30 10:50:42 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import importlib.metadata


def check_reagent() -> None:
    try:
        print("\nREAGENT STATUS: Loading reagents...\n"
              "\nChecking  dependencies:\n")
        importlib.import_module("numpy")
        importlib.import_module("pandas")
    except ModuleNotFoundError:
        print("Required packages not found\n"
              "\nTo ensure it works, try:\n")
        print("pip install -r ex0/requirements.txt\n"
              "and after:\n"
              "python3 ex0/loading.py\n")
        print("Or:\n\npoetry install\n"
              "and after:\n"
              "poetry run python ex0/loading.py")
    else:
        version_panda: str = importlib.metadata.version("pandas")
        version_numpy: str = importlib.metadata.version("numpy")
        print(f"[OK] pandas ({version_panda}) - Data manipulation ready")
        print(f"[OK] numpy ({version_numpy}) - Numerical computation ready\n")
        print("pip vs Poetry:\n"
              " requirements.txt declares what to install; pip "
              "resolves it at install time.\n"
              " pyproject.toml declares the same constraints, "
              "and Poetry pins the resolved\n"
              " versions in poetry.lock so every install is identical.\n")
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    check_reagent()
