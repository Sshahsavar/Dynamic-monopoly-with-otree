from otree.api import *

doc = """
    This app is based on the Dynamic Monopoly game, which has 3 players and 3 rounds.
    Player 1 and Player 2 are consumers who buy a good from Player 3,
    who acts as the firm, across two periods.
    First, the consumers set their purchasing power for each period.
    After that, the firm sets the price for both periods.
    Each player receives +10% of their previous round’s
    payoff as the endowment for the next round. If the players buy a good,
    all players are penalized $100 for each purchase in each year in that round.

Player 1 is a low-type consumer, and Player 2 is a high-type consumer.

player 1 : c_low
player2 : c_high
player 3 : firm

endowment at first:
 c_low = 1000
 c_high = 1500
 firm = 1200

Production cost = 600

"""

class C(BaseConstants):
    NAME_IN_URL = 'pricing_game'
    PLAYERS_PER_GROUP = 3
    NUM_ROUNDS = 3
    ENDOWMENT_LOW = cu(1000)
    ENDOWMENT_HIGH = cu(1500)
    ENDOWMENT_FIRM = cu(1200)
    COST = cu(600)
    punishment  = cu(100)
    intrestrate = 1.1

class Subsession(BaseSubsession):
    def creating_session(self):
        for group in self.get_groups():
            for player in group.get_players():
                # Assign roles and initial endowments ONLY in the first round
                if self.round_number == 1:
                    roles = ['c_low', 'c_high', 'firm']
                    player.player_role = roles[player.id_in_group - 1]

                    if player.player_role == 'c_low':
                        player.endowment = C.ENDOWMENT_LOW
                    elif player.player_role == 'c_high':
                        player.endowment = C.ENDOWMENT_HIGH
                    else:  # 'firm'
                        player.endowment = C.ENDOWMENT_FIRM



class Group(BaseGroup):
    firm_profit = models.CurrencyField(initial=0)
    def set_payoffs(self):
        players = self.get_players()
        c_low = [p for p in players if p.in_round(1).player_role == 'c_low'][0]
        c_high = [p for p in players if p.in_round(1).player_role == 'c_high'][0]
        firm = [p for p in players if p.in_round(1).player_role == 'firm'][0]

        punishment_year = 0
        firm_profit = cu(0)
        # Initialize all players' payoffs to their current endowment
        for p in players:
            p.payoff = p.endowment

        # --- For c_low ---
        if firm.price_1 <= c_low.price_c_low_1 + c_low.price_c_low_2:
            punishment_year += 2
            firm_profit += firm.price_1 - C.COST
            c_low.payoff +=  c_low.price_c_low_1 + c_low.price_c_low_2 - firm.price_1
        elif firm.price_2 <= c_low.price_c_low_2:
            punishment_year += 1
            firm_profit += firm.price_2 - C.COST
            c_low.payoff +=  c_low.price_c_low_2 - firm.price_2
        else:
            pass
        # --- For c_high ---
        if firm.price_1 <= c_high.price_c_high_1 + c_high.price_c_high_2:
            punishment_year += 2
            firm_profit += firm.price_1 - C.COST
            c_high.payoff +=  c_high.price_c_high_1 + c_high.price_c_high_2 - firm.price_1
        elif firm.price_2 <= c_high.price_c_high_2:
            punishment_year += 1
            firm_profit += firm.price_2 - C.COST
            c_high.payoff +=  c_high.price_c_high_2 - firm.price_2
        else:
            pass
        # --- Firm payoff ---

        c_high.payoff = c_high.payoff - punishment_year * C.punishment
        c_low.payoff  = c_low.payoff - punishment_year * C.punishment

        firm.payoff +=  firm_profit - punishment_year * C.punishment


class Player(BasePlayer):
    player_role = models.StringField()
    endowment = models.CurrencyField()

    price_c_low_1 = models.CurrencyField(label='How much you want to pay for this good now?')
    price_c_low_2 = models.CurrencyField(label='How much you will pay for this good next year?')
    price_c_high_1 = models.CurrencyField(label='How much you want to pay for this good now?')
    price_c_high_2 = models.CurrencyField(label='How much you will pay for this good next year?')
    price_1 = models.CurrencyField(label='What is the price now?')
    price_2 = models.CurrencyField(label='What will the price be next year?')

    def get_max_price_c_low_1(self):
        return self.endowment

    def get_max_price_c_low_2(self):
        return self.endowment

    def get_max_price_c_high_1(self):
        return self.endowment

    def get_max_price_c_high_2(self):
        return self.endowment

    def get_max_price_1(self):
        return self.endowment

    def get_max_price_2(self):
        return self.endowment