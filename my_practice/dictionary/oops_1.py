class Team:
    def __init__(self, name:str):
        self.name=name
        self.players=[]

    def add_members(self,player):
        self.players.append(player)
        return f"member got added : {player.name}"

    def count_member(self):
        count=len(self.players)
        return count







class Player:
    def __init__(self, name:str , age:int):
        self.name=name
        self.age=age

    


if __name__=="__main__":
    veg=Team("Veg")
    p1=Player("Amit",36)
    p2=Player("Sugandha",34)
    s1=veg.add_members(p1)
    print(s1)
    s2=veg.add_members(p2)
    print(s2)
    c= veg.count_member()
    print(c)
    
    
    
        