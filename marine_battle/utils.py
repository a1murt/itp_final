import re
import functools


def log_action(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {result}")
        return result
    return wrapper


def hit_history(history):
    for entry in history:
        if entry['result'] in ('hit', 'sunk'):
            yield entry


def shots_by_player(history, player_name):
    for entry in history:
        if entry['player'] == player_name:
            yield entry


def validate_coordinate(text):
    pattern = re.compile(r'^[A-Ja-j][0-9]$')
    return bool(pattern.fullmatch(text.strip()))


def get_accuracy(history, player_name):
    shots = list(filter(lambda e: e['player'] == player_name, history))
    hits = list(filter(lambda e: e['result'] in ('hit', 'sunk'), shots))
    if not shots:
        return 0.0
    return round(len(hits) / len(shots) * 100, 1)


def get_all_shots(history):
    return list(map(lambda e: e['shot'], history))
