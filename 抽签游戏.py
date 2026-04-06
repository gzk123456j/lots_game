import random
import time
from collections import Counter

#总共的签字
lots={"red":[int(x) for x in range(1,5)]*4,"green":[int(x) for x in range(1,5)]*4,"black":[int(x) for x in range(1,5)]*4,"white":[int(x) for x in range(1,5)]*4}


#颜色
colour=["red","green","black","white"]

#片面发签子
one_side={"red":[],"green":[],"black":[],"white":[]}

def one_side_lots(total_list,split_list):
    for i in range(40):
        col=random.choice(colour)
        split_list[col].append(total_list[col].pop())
    return split_list

one_side_lots(lots,one_side)

print(f"片面区的签子为{one_side}")
print(f"公共区的签子为{lots}")




#特制盒子
player_one_side_choice=[]
computer_one_side_choice=[]
total_choice=[]

#签子制作
make_oneside_lots=[]
make_public_lots=[]

#制作片面区
def make_oneside_box(list1,list2,n,total_list,list3):
    for i in range(n):
        if random.random() < 0.5:
            colour=["red","green","black","white"]
            co=random.choice(colour)
            while total_list[co] == []:
                co = random.choice(colour)
            list1.append(total_list[co].pop())
            list2.append(co)
            touble = (co,list1[i])
            list3.append(touble)
        else:
            colour=["red","green","black","white"]
            co=random.choice(colour)
            while total_list[co] == []:
                co = random.choice(colour)
            list1.append(co)
            list2.append(one_side[co].pop())
            touble = (co,list2[i])
            list3.append(touble)

    return list1,list2,list3
            
make_oneside_box(player_one_side_choice,computer_one_side_choice,40,one_side,make_oneside_lots)

#制作公共区
def make_public_box(list1,n,total_lots,list2):
    for i in range(n):
        if random.random() < 0.5:
            colour=["red","green","black","white"]
            co=random.choice(colour)
            while total_lots[co] == []:
                co = random.choice(colour)
            list1.append(total_lots[co].pop())
            touble = (co,list1[i])
            list2.append(touble)
        else:
            colour=["red","green","black","white"]
            co=random.choice(colour)
            while total_lots[co] == []:
                co = random.choice(colour)
            touble = (co,total_lots[co].pop())
            list1.append(co)
            list2.append(touble)
    return list1,list2

make_public_box(total_choice,24,lots,make_public_lots)



print(f"玩家看到的一面是{player_one_side_choice},\n电脑看到的一面是{computer_one_side_choice},\n签子的制作为{make_oneside_lots}")




print(f"公用的签子是{total_choice},\n制作签子为{make_public_lots}")


#玩家基本信息
player_lots = []
player_score =0
player_remember=[]

#电脑签子
computer_lots=[]
computer_score=0
computer_remember=[]

#对局准备
rounds=0
change=True

while player_score < 10 and computer_score < 10:
    

    #玩家抽签
    if change == True:
        player_choice = input("请选择要从公共区拿签子还是在前面片面区拿签子")
        if player_choice == "public":
            print(f"公共区的签子露出来的是{total_choice},请选择一个")
            public_lots_choice=int(input("请输入你要选择的编号"))
            num = make_public_lots.pop(public_lots_choice)
            computer_remember.append(total_choice[public_lots_choice])
            del total_choice[public_lots_choice]
            player_lots.append(num)
            rounds += 1
            print(f"你获得的签子是{num},你的签子有{player_lots},这是第{rounds}回合,你记得电脑拿的签子你看到{player_remember}")
            change = False
            time.sleep(0.5)

        elif player_choice == "one_side":
            print(f"片面区的签子露出来的是{player_one_side_choice},请选择一个")
            one_side_lots_choice = int(input("请输入你要选择的编号"))
            computer_remember.append(computer_one_side_choice[one_side_lots_choice])
            del player_one_side_choice[one_side_lots_choice]
            del computer_one_side_choice[one_side_lots_choice]
            num = make_oneside_lots.pop(one_side_lots_choice)
            player_lots.append(num)
            rounds += 1
            print(f"你获得的签子是{num},你的签子有{player_lots},这是第{rounds}回合,你记得电脑拿的签子你看到{player_remember}")
            change =False
            time.sleep(0.5)

    #电脑抽签
    elif change == False:
        if random.random() < 0.8:
            if computer_one_side_choice != []:
                nums=random.randint(0,(len(computer_one_side_choice)-1))
                computer_lots.append(make_oneside_lots.pop(nums))
                player_remember.append(player_one_side_choice[nums])
                rounds += 1
                print(f"电脑抽走的签子你看到的是{player_one_side_choice[nums]},这是第{rounds}回合,{computer_lots}1")
                del computer_one_side_choice[nums]
                del player_one_side_choice[nums]
                change =True

            else:
                nums=random.randint(0,(len(total_choice)-1))
                a = make_public_lots.pop(nums)
                computer_lots.append(a)
                player_remember.append(a)
                print(f"电脑抽走的签子你看到的是{a},这是第{rounds}回合,{computer_lots}2")
                del total_choice[nums]
                change =True

        else:
                nums=random.randint(0,(len(total_choice)-1))
                a = make_public_lots.pop(nums)
                computer_lots.append(a)
                player_remember.append(a)
                print(f"电脑抽走的签子你看到的是{a},这是第{rounds}回合,{computer_lots}2")
                del total_choice[nums]
                change =True

    #玩家博弈和得分
    counter = Counter(player_lots)
    for i in player_lots:
        if counter[i] > 1:
            player_choice = input(f"你现在有重复的签子{i}，你可以选择宣告，质疑或沉默，对应1，2，3")

            if player_choice == '1':

                for x in range(2):
                    player_lots.remove(i)

                if i not in computer_lots:
                    player_score += 1
                    print(f"恭喜你，你的签子{i}不在对方手里，你现在的得分是{player_score},电脑的得分是{computer_score}")
                else:
                    player_score -=1
                    computer_score += 1
                    print(f"很遗憾，你的签子{i}在对方手里，你现在的得分是{player_score},电脑的得分是{computer_score}")
            
            elif player_choice == '2':

                for x in range(2):
                    player_lots.remove(i)

                if i not in computer_lots:
                    player_score -= 2
                    computer_score += 2
                    print(f"很遗憾，你的签子{i}不在对方手里，你现在的得分是{player_score},电脑的得分是{computer_score}")

                else:
                    player_score +=3
                    print(f"恭喜你，你的签子{i}在对方手里，你现在的得分是{player_score},电脑的得分是{computer_score}")
            
            elif player_choice == '3':
                continue
    
    #电脑博弈和得分
    counter = Counter(computer_lots)
    for i in computer_lots:
        if counter[i] > 1:
            if i in computer_remember:
                continue
                
            elif i[0] in computer_remember or i[1] in computer_remember:
                for x in range(2):
                    computer_lots.remove(i)
                if i  in player_lots:
                    computer_score += 3
                    print(f"电脑质疑成功，{i}在你手中，电脑得分{computer_score}，你得分{player_score}")
                
                else:
                    player_score += 2
                    computer_score -= 2
                    print(f"电脑质疑失败，{i}在不在你手中，电脑得分{computer_score}，你得分{player_score}")

            
            else:
                for x in range(2):
                    computer_lots.remove(i)
                if i not in player_lots:
                    computer_score += 1
                    print(f"电脑宣告成功，{i}在你手中，电脑得分{computer_score}，你得分{player_score}")
                
                else:
                    player_score -= 1
                    computer_score += 1
                    print(f"电脑宣告失败，{i}在不在你手中，电脑得分{computer_score}，你得分{player_score}")

    
    if make_oneside_lots == []:
        lots={"red":[int(x) for x in range(1,5)]*4,"green":[int(x) for x in range(1,5)]*4,"black":[int(x) for x in range(1,5)]*4,"white":[int(x) for x in range(1,5)]*4}
        one_side={"red":[],"green":[],"black":[],"white":[]}

        one_side_lots(lots,one_side)
        make_oneside_box(player_one_side_choice,computer_one_side_choice,40,one_side,make_oneside_lots)

    if make_public_lots == []:
        lots={"red":[int(x) for x in range(1,5)]*4,"green":[int(x) for x in range(1,5)]*4,"black":[int(x) for x in range(1,5)]*4,"white":[int(x) for x in range(1,5)]*4}
        one_side={"red":[],"green":[],"black":[],"white":[]}

        total_choice=[]
        one_side_lots(lots,one_side)
        make_oneside_box(player_one_side_choice,computer_one_side_choice,40,one_side,make_oneside_lots)
        make_public_box(total_choice,24,lots,make_public_lots)



    if computer_score >= 10:
        print("很遗憾，你输了")
        break

    if player_score >= 10:
        print("恭喜你，你赢了" )
        break


