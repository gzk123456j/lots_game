import random
from collections import Counter

#定义签子
class Lot(object):
    def __init__(self,colour,points):
        self.colour = colour
        self.points = points

    def __str__(self):
        return f"这个签子的颜色是{self.colour},点数是{self.points}"
    
    def __repr__(self):
        return f"Lot({self.colour},{self.points})"

    def __eq__(self, other):
        if not isinstance(other,Lot):
            return False
        return self.colour == other.colour and self.points == other.points
    
    def __hash__(self):
        return hash((self.colour,self.points))
        

#设定玩家
class Player(object):
    def __init__(self,name):
        self.name = name    
        self.hand = []
        self.partial_sight = []
        self.chip = 100
        self.remember = [] 
        
#设计电脑
class Computer(object):
    def __init__(self,name):
        self.hand = []
        self.name = name
        self.partial_sight = []
        self.chip = 100
        self.remember =[]

#制作特殊盒子
class Special_Box(object):
    def __init__(self):
        self.public_area = []
        self.partial_area = []
    
    def public_area_lots(self,lots):
        for i in range(24):
            self.public_area.append(lots.pop())
        return self.public_area

    def partial_area_lots(self,lots):
        for i in range(40):
            self.partial_area.append(lots.pop())
        return self.partial_area

#重新制作所有的签子
def make_all_lots(li):
    for i in range(4):
        for x in ("red","green","black","white"):
            for m in range(1,5):
                a = Lot(x,m)
                li.append(a)
    random.shuffle(li)
    return li

#调控双方看到的片面区的签子
def make_both_sides_partial_sight(lots,com,pl):
    for i in lots:
        if random.random() < 0.5:
            com.append(i.colour)
            pl.append(i.points)
        else:
            com.append(i.points)
            pl.append(i.colour)
    return com,pl

#控制双方看到的公共区的签子
def make_public_sight(lots,pu):
    for i in lots:
        if random.random() < 0.5:
            pu.append(i.colour)
        else:
            pu.append(i.points)
    return pu

all_lots = []
public_sight = []

player = Player("Gzk")
computer = Computer('boss')

make_all_lots(all_lots)
all_lots_copy = all_lots[:]

special_box = Special_Box()

public_lots = special_box.public_area_lots(all_lots)
public_lots_copy = public_lots[:]
partial_lots = special_box.partial_area_lots(all_lots)
partial_lots_copy = partial_lots[:]


com_sight,pl_sight = make_both_sides_partial_sight(partial_lots,computer.partial_sight,player.partial_sight)
pu = make_public_sight(public_lots,public_sight)



print(all_lots)
print(f"公共区的签子为{public_lots},片面区的签子为{partial_lots}")
print(f"玩家看到的片面区的签子是{pl_sight},\n电脑看到的片面区的签子是{com_sight},大家看到的公共区的签子为{pu}")

change = True
rounds = 0

#重置游戏
def restart_the_game():
    all_lots = []
    public_sight = []
    make_all_lots(all_lots)
    public_lots = special_box.public_area_lots(all_lots)
    partial_lots = special_box.partial_area_lots(all_lots)
    com_sight,pl_sight = make_both_sides_partial_sight(partial_lots,computer.partial_sight,player.partial_sight)
    pu = make_public_sight(public_lots,public_sight)
    computer.hand = []
    player.hand = []
    player.remember = []
    computer.remember = []
    change = True
    rounds = 0
    if random.random():
        character = True
    else:
        character = False

if random.random():
        character = True
else:
    character = False


while player.chip > 0 and computer.chip > 0:
    n = 0

    if change == True:
        player_choice = input("请选择你要在公共区还是在片面区")
        if player_choice == "one_side":
            print(f"看到的片面区的签子是{pl_sight}")
            pl = int(input("请选择你要那那个签子"))
            player.hand.append(partial_lots[pl])
            computer.remember.append(com_sight[pl])
            del pl_sight[pl]
            del com_sight[pl]
            del partial_lots[pl]
            rounds += 1
            print(f"你现在的手牌是{player.hand},这是第{rounds}回合,你的记忆有{player.remember}")
            change = False

        elif player_choice == "public":
            print(f"看到的公共区的签子是{pu}")
            pl = int(input("请选择你要那那个签子"))
            player.hand.append(public_lots[pl])
            computer.remember.append(public_lots[pl])
            del pu[pl]
            del public_lots[pl]
            rounds += 1
            print(f"你现在的手牌是{player.hand},这是第{rounds}回合,你的记忆有{player.remember}")
            change = False

        else:
            print("请选择公共区或者片面区，请按规则办事")
            continue

    if change == False:

        #主打防守反击
        if character == True:
            if com_sight == []:
                for i in pu:
                    if i in computer.remember:
                        computer.hand.append(public_lots[pu.index(i)])
                        break
                player.remember.append(public_lots[pu.index(i)])
                rounds += 1
                print(f"你看到电脑抽走的签子是{public_lots[pu.index(i)]},这是第{rounds}回合")
                del public_lots[pu.index(i)]
                del pu[pu.index(i)]
                change = True

                

            else:
                for i in com_sight:
                    if i in computer.remember:
                        computer.hand.append(partial_lots[com_sight.index(i)])
                        break
                player.remember.append(pl_sight[com_sight.index(i)])
                rounds += 1
                print(f"你看到电脑抽走的签子是{pl_sight[com_sight.index(i)]},这是第{rounds}回合")
                del pl_sight[com_sight.index(i)]
                del partial_lots[com_sight.index(i)]
                del com_sight[com_sight.index(i)]
                change = True

        #主打主动进攻
        elif character == False:
            if com_sight == []:
                for i in computer.hand:
                    if i.colour  not in pu and i.points not in pu:
                        n += 1
                    if i.colour in pu or i.points in pu:
                  
                        computer.hand.append(public_lots[pu.index(i)])
                        rounds += 1
                        print(f"你看到电脑抽走的签子是{public_lots[pu.index(i)]},这是第{rounds}回合")
                        player.remember.append(public_lots[pu.index(i)])
                        pu.remove(i)
                        del public_lots[pu.index(i)]
                        break
                        
                    if n == len(computer.hand):
                        asd = random.randint(0,len(pu)-1)
                        computer.hand.append(public_lots[asd])
                        rounds += 1
                        print(f"你看到电脑抽走的签子是{public_lots[asd]},这是第{rounds}回合")
                        player.remember.append(public_lots[asd])
                        del pu[asd]
                        del public_lots[asd]
    
            else:
                for i in computer.hand:
                    if i.colour  not in pu and i.points not in pu:
                        n += 1
                    if i.colour in com_sight or i.points in com_sight:
                        computer.hand.append(public_lots[pu.index(i)])
                        rounds += 1
                        print(f"你看到电脑抽走的签子是{public_lots[pu.index(i)]},这是第{rounds}回合")
                        player.remember.append(public_lots[pu.index(i)])
                        pu.remove(i)
                        del public_lots[pu.index(i)]
                        change = True
                        break
                        
                    if n == len(computer.hand):
                        asd = random.randint(0,len(pu)-1)
                        computer.hand.append(public_lots[asd])
                        rounds += 1
                        print(f"你看到电脑抽走的签子是{public_lots[asd]},这是第{rounds}回合")
                        player.remember.append(public_lots[asd])
                        change = True
                        del pu[asd]
                        del public_lots[asd]



    #判断机制
    if public_lots == [] or partial_lots == []:
        print("平局重新开始")
        restart_the_game()


    player_counts = Counter(player.hand)
    for k,v in player_counts.items():
        if v >= 2:
            print(f"你要重复签子{k},你要选择宣告，质疑，还是沉默")
            pl = input("请做出你的选择")
            if pl == "宣告":
                if k not in computer.hand:
                    player.chip += 15
                    computer.chip -= 10
                    print(f"你选择宣告的签子{k}电脑没有,你赢了，现在你的筹码{computer.chip},电脑的筹码{computer.chip}")
                    restart_the_game()
                    
                else:
                    player.chip -= 10
                    computer.chip += 15
                    print(f"你选择宣告的签子{k}电脑有,你输了，现在你的筹码{computer.chip},电脑的筹码{computer.chip}")
                    restart_the_game()

            if pl == "质疑":
                if k  in computer.hand:
                    player.chip += 15
                    computer.chip -= 10
                    print(f"你选择质疑的签子{k}电脑有,你赢了，现在你的筹码{computer.chip},电脑的筹码{computer.chip}")
                    restart_the_game()
                    
                else:
                    player.chip -= 10
                    computer.chip += 15
                    print(f"你选择质疑的签子{k}电脑没有,你输了，现在你的筹码{computer.chip},电脑的筹码{computer.chip}")
                    restart_the_game() 

            if pl == "沉默":
                continue

    computer_counts = Counter(computer.hand)
    if computer.hand == []:
        continue
    else:
        for k,v in computer_counts.items():
            if v >= 2:

                if character == True:
                    continue

                if character == False:
                    if k in computer.remember:
                        player.chip -= 10
                        computer.chip += 15
                        print(f"电脑选择质疑的签子是{k},你输了，现在你的筹码{computer.chip},电脑的筹码{computer.chip}")
                        restart_the_game() 

                    else:
                        co = 0
                        for i in computer.remember:
                            if k.colour == i or k.points == i:
                                co += 1
                        if co >= 6:

                            if k in computer.remember:
                                player.chip -= 10
                                computer.chip += 15
                                print(f"电脑选择质疑的签子是{k},你输了，现在你的筹码{computer.chip},电脑的筹码{computer.chip}")
                                restart_the_game() 
                            else:
                                player.chip += 15
                                computer.chip -= 10
                                print(f"电脑选择质疑的签子是{k},你赢了，现在你的筹码{computer.chip},电脑的筹码{computer.chip}")
                                restart_the_game() 

                        else:
                            if k in computer.remember:
                                player.chip += 15
                                computer.chip = 10
                                print(f"电脑选择质疑的签子是{k},你赢了，现在你的筹码{computer.chip},电脑的筹码{computer.chip}")
                                restart_the_game() 
                            else:
                                player.chip -= 10
                                computer.chip += 15
                                print(f"电脑选择质疑的签子是{k},你输了，现在你的筹码{computer.chip},电脑的筹码{computer.chip}")
                                restart_the_game() 
    
    if computer.chip <= 0:
        print("你赢了")

    if player.chip <=  0:
        print("你输了") 



               
    

                













