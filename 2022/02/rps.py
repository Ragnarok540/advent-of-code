from enum import auto, Enum


class RPS(Enum):
    ROCK = auto()
    PAPER = auto()
    SCISSORS = auto()

    @classmethod
    def winner(cls, move):
        match move:
            case cls.ROCK:
                return cls.PAPER
            case cls.PAPER:
                return cls.SCISSORS
            case cls.SCISSORS:
                return cls.ROCK

    @classmethod
    def score_round(cls, round):
        opp_moves = {
            'A': cls.ROCK,
            'B': cls.PAPER,
            'C': cls.SCISSORS
        }
        you_moves = {
            'X': cls.ROCK,
            'Y': cls.PAPER,
            'Z': cls.SCISSORS
        }
        opp, you = round
        if opp_moves[opp] == cls.winner(you_moves[you]):
            return you_moves[you].value
        if opp_moves[opp] == you_moves[you]:
            return 3 + you_moves[you].value
        if cls.winner(opp_moves[opp]) == you_moves[you]:
            return 6 + you_moves[you].value


rounds = []

with open('input.txt', 'r') as input:
    for line in input:
        rounds.append(tuple(line.split()))

total = 0

for round in rounds:
    score = RPS.score_round(round)
    total += score

print('part 1:', total)  # 10718
