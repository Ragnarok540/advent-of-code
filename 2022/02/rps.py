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
    def loser(cls, move):
        match move:
            case cls.PAPER:
                return cls.ROCK
            case cls.SCISSORS:
                return cls.PAPER
            case cls.ROCK:
                return cls.SCISSORS

    @classmethod
    def score_round_part_1(cls, round):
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

    @classmethod
    def score_round_part_2(cls, round):
        opp_moves = {
            'A': cls.ROCK,
            'B': cls.PAPER,
            'C': cls.SCISSORS
        }
        opp, you = round
        match you:
            case 'X':
                return cls.loser(opp_moves[opp]).value
            case 'Y':
                return 3 + opp_moves[opp].value
            case 'Z':
                return 6 + cls.winner(opp_moves[opp]).value


rounds = []

with open('input.txt', 'r') as input:
    for line in input:
        rounds.append(tuple(line.split()))

total_part_1 = 0
total_part_2 = 0

for round in rounds:
    total_part_1 += RPS.score_round_part_1(round)
    total_part_2 += RPS.score_round_part_2(round)

print('part 1:', total_part_1)  # 10718
print('part 2:', total_part_2)  # 14652
