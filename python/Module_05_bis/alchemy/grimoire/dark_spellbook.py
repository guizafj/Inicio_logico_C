# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   dark_spellbook.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 21:12:28 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 22:43:40 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    ingredients: list[str] = ["bats", "frogs", "arsenic", "eyeball"]
    return ingredients


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    this_work: str = validate_ingredients(ingredients)
    if this_work == "VALID":
        return f"Spell recorded: {spell_name} {ingredients}"
    return f"Spell reject: {spell_name} {ingredients}"
