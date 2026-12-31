# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   light_spellbook.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 21:09:56 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 22:25:05 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def light_spell_allowed_ingredients() -> list[str]:
    ingredients: list[str] = ["earth", "air", "fire", "water"]
    return ingredients


def light_spell_record(spell_name: str, ingredients: str) -> str:
    from .light_validator import validate_ingredients
    this_work: str = validate_ingredients(ingredients)
    if this_work == "VALID":
        return f"Spell recorded: {spell_name} ({ingredients})"
    else:
        return f"Spell reject: {spell_name} ({ingredients})"
