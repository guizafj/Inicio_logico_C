#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   recipes.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 20:17:18 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 20:35:36 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .. import potions
from alchemy.elements import create_air
import elements


def lead_to_gold() -> str:
    air: str = create_air()
    fire: str = elements.create_fire()
    strength_potion: str = potions.strength_potion()
    return (f"Recipe transmuting Lead to Gold: brew '{air}' "
            f"and '{strength_potion}' mixed with '{fire}'")
