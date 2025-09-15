from otree.api import *
from .models import C


# --- Intro Page ----
class Intro(Page):
    def is_displayed(self):
        return True


# --- Consumer c_low Page ----
class C_Low(Page):
    form_model = 'player'
    form_fields = ['price_c_low_1', 'price_c_low_2']

    def is_displayed(self):
        # Displays if the player's role from Round 1 is 'c_low'
        return self.player.in_round(1).player_role == 'c_low'

    def vars_for_template(self):
        # Shows the endowment for the CURRENT round
        return dict(endowment=self.player.endowment)


# --- Consumer c_high Page ----
class C_High(Page):
    form_model = 'player'
    form_fields = ['price_c_high_1', 'price_c_high_2']

    def is_displayed(self):
        # Displays if the player's role from Round 1 is 'c_high'
        return self.player.in_round(1).player_role == 'c_high'

    def vars_for_template(self):
        # Shows the endowment for the CURRENT round
        return dict(endowment=self.player.endowment)


# --- Wait for Consumers ----
class AfterConsumersWaitPage(WaitPage):
    wait_for_all_groups = False


# --- Firm Page ----
class Firm(Page):
    form_model = 'player'
    form_fields = ['price_1', 'price_2']

    def is_displayed(self):
        # Displays if the player's role from Round 1 is 'firm'
        return self.player.in_round(1).player_role == 'firm'

    def vars_for_template(self):
        group = self.group

        # Get the CURRENT round's players to access their choices
        c_low = [p for p in group.get_players() if p.in_round(1).player_role == 'c_low'][0]
        c_high = [p for p in group.get_players() if p.in_round(1).player_role == 'c_high'][0]

        return dict(
            c_low_price_1=c_low.price_c_low_1,
            c_low_price_2=c_low.price_c_low_2,
            c_high_price_1=c_high.price_c_high_1,
            c_high_price_2=c_high.price_c_high_2,
            # Shows the firm's endowment for the CURRENT round
            endowment=self.player.endowment
        )


# --- Wait for Firm ----
class ResultsWaitPage(WaitPage):
    after_all_players_arrive = 'set_payoffs'


# --- Results Page ----
class Results(Page):
    def is_displayed(self):
        return True

    def vars_for_template(self):
        return dict(
            role=self.player.in_round(1).player_role,
            payoff=self.player.payoff,
            group_firm_profit=self.group.firm_profit,

        )

    def before_next_page(self):
        # Give new endowment for the next round based on payoff
        if self.player.round_number < C.NUM_ROUNDS:
            next_player = self.player.in_round(self.player.round_number + 1)
            next_player.endowment = cu(self.player.payoff * C.intrestrate)



# --- Page Sequence ----
page_sequence = [
    Intro,
    C_Low,
    C_High,
    AfterConsumersWaitPage,
    Firm,
    ResultsWaitPage,
    Results
]