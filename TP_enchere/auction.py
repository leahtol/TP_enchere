# TODO !

from itertools import count

# CLI = Command Line Interface
from utils import Cli

class Auction():

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()
        self.auction_name = "Generic"
        self.opening_bid = None
        self.bidders = []
        self.standing_bid = None
        self.winner = None
        

    
    def play_opening_bid(self):
        self.cli.display(f'Started auction of type: {self.auction_name}')
        opening_bid = self.cli.prompt('Please enter the amount for the opening bid:')
        self.opening_bid = int(opening_bid)
        self.standing_bid = self.opening_bid  # initialize
        self.cli.display(f"Opening bid is: {self.opening_bid}")
        return self.opening_bid

    def play_input_bidders(self):
        bidders = []
        for index in count(1):
            bidder = self.cli.prompt(
                f"Enter name for bidder {index} (enter nothing to move on):"
            )
            if not bidder:
                break
            bidders.append(bidder)

        self.bidders = bidders
        self.cli.display(f"\nBidders are: {', '.join(self.bidders)}\n")
        return self.bidders

    def play_display_winner(self):
        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {self.winner}. Winning bid is {self.standing_bid}.")
