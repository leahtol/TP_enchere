# pylint: disable=missing-docstring
# pylint: disable=missing-docstring

# pylint: disable=missing-docstring

from auction import Auction


class EnglishAuction(Auction):

    def __init__(self, cli=None):
        super().__init__(cli)
        self.auction_name = "English"

    def play(self):
        self.play_opening_bid()
        self.play_input_bidders()


        # Continue until all bidders pass
        while True:
            all_pass = True

            for bidder in self.bidders:
                bid = self.cli.prompt(
                    f"Standing bid is {self.standing_bid}. {bidder} bids:"
                )

                # Bidder passes
                if not bid:
                    continue

                bid = int(bid)

                # Must be higher
                if bid > self.standing_bid:
                    self.standing_bid = bid
                    self.winner = bidder
                    all_pass = False

            # If everyone passed → auction ends
            if all_pass:
                break

        self.play_display_winner()


if __name__ == "__main__":
    auction = EnglishAuction()
    auction.play()