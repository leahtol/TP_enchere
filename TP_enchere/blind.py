# pylint: disable=missing-docstring
from auction import Auction
from itertools import count

# CLI = Command Line Interface
from utils import Cli


class BlindAuction(Auction):

    def __init__(self, cli=None):
        super().__init__(cli)
        self.auction_name = "Blind"

    def play(self):
        self.play_opening_bid()
        self.play_input_bidders()

        for bidder in self.bidders:
            bid = self.cli.prompt(
                f"Opening bid is {self.opening_bid}. {bidder} bids:"
            )
            bid = int(bid)

            if bid > self.standing_bid:
                self.standing_bid = bid
                self.winner = bidder

        self.play_display_winner()


if __name__ == "__main__":
    auction = BlindAuction()
    auction.play()