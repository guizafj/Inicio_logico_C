# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_achievement_tracker.py                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/21 16:38:09 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/19 15:14:05 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random

achievement_list = set([
        "Crafting Genius", "Worls Savior", "Master Explorer",
        "Collector Supreme", "Untouchable", "Boss Slayer",
        "Strategist", "Unstoppable", "Speed Runner", "Survivor",
        "Treasure Hunter", "First Steps", "Sharp Mind",
    ])


def gen_player_achievements() -> set[str]:
    k = random.randint(4, 8)
    new_set = set(random.sample(list(achievement_list), k=k))
    return new_set


def analize_team() -> None:
    carmen = gen_player_achievements()
    dolores = gen_player_achievements()
    carlos = gen_player_achievements()
    ode = gen_player_achievements()
    print(
        f"Player Carmen: {carmen}\n"
        f"Player Dolores: {dolores}\n"
        f"Player Carlos: {carlos}\n"
        f"Player Ode: {ode}\n"
        )
    union = set().union(carmen, dolores, carlos, ode)
    print(f"All distinct achievements: {union}\n")
    common = carmen.intersection(dolores, carlos, ode)
    print(f"Common achievements: {common}\n")
    print(
        f"Only Carmen have: {carmen.difference(dolores, carlos, ode)}\n"
        f"Only Dolores have: {dolores.difference(carmen, carlos, ode)}\n"
        f"Only Carlos have: {carlos.difference(carmen, dolores, ode)}\n"
        f"Only Ode have: {ode.difference(carmen, dolores, carlos)}\n"
    )
    print(
        f"Carmen is missing: {achievement_list.difference(carmen)}\n"
        f"Dolores is missing: {achievement_list.difference(dolores)}\n"
        f"Carlos is missing: {achievement_list.difference(carlos)}\n"
        f"Ode is missing: {achievement_list.difference(ode)}"
    )


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    analize_team()
