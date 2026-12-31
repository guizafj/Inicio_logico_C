# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_1.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 19:36:08 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 23:11:02 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy


def create_any() -> None:
    print("=== Alembic 1 ===\n"
          "Accessing the alchemy module using 'import alchemy'")
    air: str = alchemy.create_air()
    print(f"Testing create_air: {air}\n"
          "Now show that not all functions can be reached\n\n"
          "This will raise an exception\n")
    try:
        so = alchemy.create_earth()  # type: ignore[attr-defined] # noqa: F841
    except AttributeError as error:
        print(error)


if __name__ == "__main__":
    create_any()
