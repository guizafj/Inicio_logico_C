# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_transmutation_0.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 20:36:29 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 20:45:28 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy.transmutation.recipes


def got_to_transmutation() -> None:
    make_gold: str = alchemy.transmutation.lead_to_gold()
    print("=== Transmutation 0 ===\n"
          "Using file alchemy/transmutation/recipes.py directly")
    print(f"Testing lead to gold: {make_gold}")


if __name__ == "__main__":
    got_to_transmutation()
