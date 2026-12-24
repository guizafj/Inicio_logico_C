# ########################################################################### #
#   shebang: 0                                                                #
#                                                          :::      ::::::::  #
#   ft_data_stream.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: fradiaz <fradiaz@student.42malaga.com>       +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/18 18:25:19 by fradiaz             #+#    #+#            #
#   Updated: 2026/12/19 19:04:27 by fradiaz            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import typing
import random


players = [
    "carlos", "martina", "bea", "fran", "alex", "leia", "alberto"
]


actions = [
    "run", "eat", "sleep", "grab", "move", "climb", "swin", "use", "cook",
    "study", "read", "write", "chat", "hiking", "cycling", "travel", "draw",
    "sing", "dance", "trade", "transport", "sanitation"
    ]


def get_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        yield (
            random.choice(players),
            random.choice(actions)
        )


def consume_event(finish: list[tuple[str, str]]) -> list[tuple[str, str]]:
    to_deleted = random.choice(finish)
    print(f"Got event from list: {to_deleted}")
    finish.remove(to_deleted)
    return finish


if __name__ == "__main__":
    stream = get_event()
    for i in range(1000):
        new = next(stream)
        print(
            f"Event {i}: Player {new[0]}"
            f" did action {new[1]}"
            )
    players_events: list[tuple[str, str]] = []
    for i in range(0, 10):
        players_events.append(next(stream))
    print(f"Build list of 10 events: {players_events}")
    for event in range(len(players_events)):
        players_envents = consume_event(players_events)
        print(
            f"Remains in list: {players_events}"
        )
