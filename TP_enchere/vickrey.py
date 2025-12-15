from utils import Cli
from auction import Auction

class VickreyAuction():
    from auction import Auction
from itertools import count

# CLI = Command Line Interface
from utils import Cli


class VickreyAuction(Auction):

    def __init__(self, cli=None):
        super().__init__(cli)
        self.auction_name = "Vickrey"

    def play(self):
        self.play_opening_bid()
        self.play_input_bidders()

        highest_price=self.opening_bid
       

        for bidder in self.bidders:
            bid = self.cli.prompt(
                f"Opening bid is {self.opening_bid}. {bidder} bids:"
            )
            bid = int(bid)
            

            if bid > highest_price:
                self.winner = bidder
                self.standing_bid=highest_price
                highest_price=bid
            elif bid > self.standing_bid:
                self.standing_bid=bid

                

        self.play_display_winner()



if __name__ == "__main__":
    auction = VickreyAuction()
    auction.play()
