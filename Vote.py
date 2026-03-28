class VOTE:

    def __init__(self,candidate,party):
        self.candidate = candidate
        self.party = party
        self.vote=0
        print(candidate, "of party ",party," is sucessfuly registered")

    def NameChange(self,name):
        self.candidate=name
        print("Name Change Sucessfuly")

    def ChangeParty(self,party_new):
        self.party=party_new
        print("Party changed sucessfuly")

    def Vote(self, voter_name):
        self.vote = self.vote+1
        print(voter_name," voted to ",self.party)

    def ShowVote(self):
        print("Total Votes of ",self.party," = ",self.vote)

    
BJP=VOTE("MODI","BJP")
CONGRESS = VOTE("Rahul","Congress")
BJD = VOTE("naveen","BJD")

BJP.Vote("somya")
BJD.Vote("abhaya")
BJD.Vote("chinmin baba")

BJP.ShowVote() 
BJD.ShowVote()
CONGRESS.ShowVote()

