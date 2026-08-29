from typing import Generator
import random


Event = tuple[str, str]


def gen_event() -> Generator[Event, None, None]:

    players = ["alice", "bob", "charlie", "dylan"]
    actions = ["run", "eat", "sleep", "grab", "move",
               "swim", "climb", "release", "use"]

    while True:
        player = random.choice(players)
        action = random.choice(actions)
        yield (player, action)


def consume_event(events_list: list[Event]) -> Generator[Event, None, None]:
    while len(events_list) > 0:
        index = random.randrange(len(events_list))
        event = events_list.pop(index)
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")

    stream = gen_event()
    for i in range(1000):
        player, action = next(stream)
        print(f"Event {i}: Player {player} did action {action}")

    events_10: list[Event] = []
    for _ in range(10):
        events_10.append(next(stream))

    print(f"\n>>> Built list of 10 events:\n{events_10}\n")

    for event in consume_event(events_10):
        print(f"--> Got event from list: {event}\n")
        print(f"--> Remains in list: {events_10}\n")


if __name__ == "__main__":
    main()
