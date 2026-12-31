# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_kaboom_0.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/29 21:16:24 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/29 22:58:58 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def make_spell() -> None:
    from alchemy.grimoire.light_spellbook import light_spell_record
    spell_nature: str = light_spell_record("Nature", "Earth, water, wind, sun")
    print("=== Kaboom 0 ===\n"
          "Using grimoire module directly")
    print(f"Testing record light spell: {spell_nature}")


if __name__ == "__main__":
    make_spell()
