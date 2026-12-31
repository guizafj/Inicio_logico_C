# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   construct.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/28 17:20:10 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/30 10:47:43 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import os
import site
import sys


def detect_env() -> None:
    if sys.prefix == sys.base_prefix:
        print("\nLABORATORY STATUS: You are working in the open\n")
        print(f"Current Python: {sys.executable}\n"
              "Virtual Environment: None detected\n")
        print("WARNING: You are in the global environment!\n"
              "Every reagent you install here leaks into the whole system.\n")
        print("To seal the laboratory, run:\n"
              "python3 -m venv lab_env\n"
              "source lab_env/bin/activate # On Unix\n"
              "lab_env\\Scripts\\activate # On Windows\n")
        print("Then run this program again")
    else:
        print("\nLABORATORY STATUS: The laboratory is sealed\n")
        print(f"Current Python: {sys.executable}\n"
              f"Virtual Environment: {os.path.basename(sys.prefix)}\n"
              f"Environment Path: {sys.prefix}\n")
        print("SUCCESS: You are working in an isolated environment!\n"
              "Safe to install reagents without affecting\n"
              "the global system.\n")
        print("Reagent installation path:\n"
              f"{site.getsitepackages()[0]}")


if __name__ == "__main__":
    detect_env()
