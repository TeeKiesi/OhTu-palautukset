class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        elif player_name == self.player2_name:
            self.player2_score += 1

    def get_score(self):
        player1_score = self.player1_score
        player2_score = self.player2_score

        if player1_score == player2_score:
            return self.equal_state(player1_score)

        elif player1_score >= 4 or player2_score >= 4:
            score_difference = player1_score - player2_score
            return self.end_game_state(score_difference)

        else:
            return self.early_game_state(player1_score, player2_score)

    def equal_state(self, player1_score):
        result = {0: "Love-All", 1: "Fifteen-All", 2: "Thirty-All"}
        return result.get(player1_score, "Deuce")

    def end_game_state(self, score_difference):
        result = {1: "Advantage player1", -1: "Advantage player2"}

        if score_difference >= 2:
            return "Win for player1"
        elif score_difference <= -2:
            return "Win for player2"

        return result.get(score_difference)

    def early_game_state(self, player1_score, player2_score):
        score = {0: "Love", 1: "Fifteen", 2: "Thirty", 3: "Forty"}

        return score[player1_score] + "-" + score[player2_score]
