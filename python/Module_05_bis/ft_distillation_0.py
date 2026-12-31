# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_distillation_0.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 20:09:25 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 22:58:48 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from alchemy import potions


def got_to_potions() -> None:
    healing: str = potions.healing_potion()
    strength: str = potions.strength_potion()
    print("=== Distillation 0 ===\n"
          "Direct access to alchemy/potions.py")
    print(f"Testing strength_potion: {strength}")
    print(f"Testing healing_potion: {healing}")


if __name__ == "__main__":
    got_to_potions()
