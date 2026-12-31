# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_0.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 19:35:13 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 22:58:36 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import elements


def alembic_fire() -> None:
    print("=== Alembic 0 ===")
    print("Using: 'import ...' structure to access elements.py")
    fire: str = elements.create_fire()
    print(f"Testing create_fire: {fire}")


if __name__ == "__main__":
    alembic_fire()
