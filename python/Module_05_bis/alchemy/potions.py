#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   potions.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 19:52:26 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 20:26:48 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import elements
import alchemy.elements


def healing_potion() -> str:
    air: str = alchemy.elements.create_air()
    earth: str = alchemy.elements.create_earth()
    return (f"Healing potion brewed with '{earth}' and '{air}'")


def strength_potion() -> str:
    fire: str = elements.create_fire()
    water: str = elements.create_water()
    return (f"Strength potion brewed with '{fire}' and '{water}'")
