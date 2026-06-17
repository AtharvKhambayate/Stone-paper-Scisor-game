while True:
    ch=int(input("\n1.To multiplayer\n2.To play with computer\n3.To Exit\n:-"))
    match ch:
        case 1:
            print()
            a=int(input("1] 3 rounds 2] End Game \n:-"))
            match a:
                case 1:
                    print("\n------------------X X X------------------\nRules:\n1.Use only lowercase letters to answer/choice\n2.To end game type ""Exit"" or leave blank\n------------------X X X------------------\n")
                    player1=input("Enter your name, Player-1 ")
                    player2=input("Enter your name, Player=2 ")
                    print()
                    round=0
                    won1=0
                    won2=0
                    while round<3:
                        a=input(f"{player1} your chance Choose one from stone / paper /scisor : ")
                        b=input(f"{player2} your chance Choose one from stone / paper /scisor : ")
                        if(a=="stone" and b=="stone") or (a=="paper" and b=="paper") or(a=="scisor" and b=="scisor"):
                            print("---Tie---\n")
                            round=round+1
                        elif(a=="stone" and b=="paper") or (a=="paper" and b=="scisor") or (a=="scisor" and b=="stone"):
                            print(f"---{player2} won--- \n")
                            round=round+1
                            won2=won2+1
                        elif(a=="paper" and b=="stone") or (a=="scisor" and b=="paper") or (a=="stone" and b=="scisor"):
                            print(f"---{player1} won--- \n")
                            round=round+1
                            won1=won1+1
                        elif (a== "exit" and b=="") or (a=="" or b==""):
                            print("Exiting...")
                            break
                        else :
                            print("\nNote :- Answers should always be in small letter / Check spelling \n")
                    if won1>won2:
                        print(f"---Yahoo...!! {player1} You Won the game---")
                    elif won2>won1:
                        print(f"---Yahoo...!! {player2} You Won the game---")
                    elif won1==won2:
                        print("---Game Tie---")


                case 2:
                    print("\n------------------X X X------------------\nRules:\n1.Use only lowercase letters to answer/choice\n2.To end game type ""Exit"" or leave blank\n------------------X X X------------------\n")
                    player1=input("Enter your name, Player-1 ")
                    player2=input("Enter your name, Player=2 ")
                    won1=0
                    won2=0
                    while True:
                        print()
                        a=input(f"{player1} your chance Choose one from stone / paper /scisor : ")
                        b=input(f"{player2} your chance Choose one from stone / paper /scisor : ")
                        if(a=="stone" and b=="stone") or (a=="paper" and b=="paper") or(a=="scisor" and b=="scisor"):
                            print("---Tie---")
                        elif(a=="stone" and b=="paper") or (a=="paper" and b=="scisor") or (a=="scisor" and b=="stone"):
                            print(f"---{player2} won---")
                            won2=won2+1
                        elif(a=="paper" and b=="stone") or (a=="scisor" and b=="paper") or (a=="stone" and b=="scisor"):
                            print(f"---{player1} won---")
                            won1=won1+1
                        elif (a== "exit" and b=="") or (a=="" or b==""):
                            print("Exiting...")
                            break
                        else :
                            print("\nNote :- Answers should always be in small letter / Check spelling")
                    if won1>won2:
                        print(f"---Yahoo...!! {player1} You Won the game by {won1} points---")
                    elif won2>won1:
                        print(f"---Yahoo...!! {player2} You Won the game by {won2} points---")
                    elif won1==won2:
                        print("---Game Tie---")
                case _:
                    print("Invalid Choice... Choose again")
                    continue
                    
        case 2:
            print()
            a=int(input("1] 3 rounds 2] End Game \n:-"))
            match a:
                case 1:
                    print("\n------------------X X X------------------\nRules:\n1.Use only lowercase letters to answer/choice\n2.To end game type ""Exit"" or leave blank\n------------------X X X------------------\n")
                    round=0
                    human=0
                    comp=0
                    name=input("Enter your name : ")
                    print()
                    while round<3:
                        x=input(f"{name} Your chance choose one from stone/paper/scisor : ")
                        import random
                        choice=['stone','paper','scisor']
                        rand_choice=random.choice(choice)
                        print(rand_choice)
                        if(x=="stone" and rand_choice=="stone") or (x=="paper" and rand_choice=="paper") or(x=="scisor" and rand_choice=="scisor"):
                            print("---Tie---\n")
                            round=round+1
                        elif(x=="stone" and rand_choice=="paper") or (x=="paper" and rand_choice=="scisor") or (x=="scisor" and rand_choice=="stone"):
                            print("---Computer won---\n ")
                            round=round+1
                            comp=comp+1
                        elif(x=="paper" and rand_choice=="stone") or (x=="scisor" and rand_choice=="paper") or (x=="stone" and rand_choice=="scisor"):
                            print("---You won---\n ")
                            human=human+1
                            round=round+1
                        elif (x== "exit") or (x==""):
                            print("Exiting...\n")
                            break
                        else :
                            print("\nNote :- Answers should always be in small letter / Check spelling ")
                            print()
                            continue
                    if human>comp:
                        print(f"---Yahoo...!! {name} You Won the game---")
                    elif comp>human:
                        print(f"---Yahoo...!! Computer Won the game---")
                    elif human==comp:
                        print("---Game Tie---")

                case 2:
                    print()
                    print("\n------------------X X X------------------\nRules:\n1.Use only lowercase letters to answer/choice\n2.To end game type ""Exit"" or leave blank\n------------------X X X------------------\n")
                    name=input("Enter your name : ")
                    print()
                    human=0
                    comp=0
                    while True:
                        x=input(f"{name} Your chance choose one from stone/paper/scisor : ")
                        import random
                        choice=['stone','paper','scisor']
                        rand_choice=random.choice(choice)
                        print(rand_choice)
                        if(x=="stone" and rand_choice=="stone") or (x=="paper" and rand_choice=="paper") or(x=="scisor" and rand_choice=="scisor"):
                            print("---Tie---\n")
                        elif(x=="stone" and rand_choice=="paper") or (x=="paper" and rand_choice=="scisor") or (x=="scisor" and rand_choice=="stone"):
                            print("---Computer won---\n ")
                            comp=comp+1
                        elif(x=="paper" and rand_choice=="stone") or (x=="scisor" and rand_choice=="paper") or (x=="stone" and rand_choice=="scisor"):
                            print("---You won---\n ")
                            human=human+1
                        elif (x== "exit") or (x==""):
                            print("Exiting...")
                            break
                        else :
                            print("\nNote :- Answers should always be in small letter / Check spelling ")
                            print()
                    if human>comp:
                        print(f"---Yahoo...!! {name} Won the game by {human} points---")
                    elif comp>human:
                        print(f"---Yahoo...!! Computer Won the game by {comp} points---")
                    else:
                        print("---Game Tie---")
                case _:
                    print("Invalid Choice... Choose again")
                    continue
        case 3:
            print("\nExiting...\n")
            break
        case _:
            print("Invalid Choice...Choose again")
            print()
            continue
        
    
