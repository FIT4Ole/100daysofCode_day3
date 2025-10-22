game_over = '''
┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼
███▀▀▀██┼███▀▀▀███┼███▀█▄█▀███┼██▀▀▀
██┼┼┼┼██┼██┼┼┼┼┼██┼██┼┼┼█┼┼┼██┼██┼┼┼
██┼┼┼▄▄▄┼██▄▄▄▄▄██┼██┼┼┼▀┼┼┼██┼██▀▀▀
██┼┼┼┼██┼██┼┼┼┼┼██┼██┼┼┼┼┼┼┼██┼██┼┼┼
███▄▄▄██┼██┼┼┼┼┼██┼██┼┼┼┼┼┼┼██┼██▄▄▄
┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼
███▀▀▀███┼▀███┼┼██▀┼██▀▀▀┼██▀▀▀▀██▄┼
██┼┼┼┼┼██┼┼┼██┼┼██┼┼██┼┼┼┼██┼┼┼┼┼██┼
██┼┼┼┼┼██┼┼┼██┼┼██┼┼██▀▀▀┼██▄▄▄▄▄▀▀┼
██┼┼┼┼┼██┼┼┼██┼┼█▀┼┼██┼┼┼┼██┼┼┼┼┼██┼
███▄▄▄███┼┼┼─▀█▀┼┼─┼██▄▄▄┼██┼┼┼┼┼██▄
┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼┼'''

def play_game():
    print('''
*******************************************************************************
    ''')
    print('''Welcome to Operation: Tea & Treachery
    
It’s 1943 in the sleepy village of Upper Crumpet-on-the-Wold. You are Major Nigel Crumblebottom, a retired cricket umpire turned secret agent, tasked with uncovering a suspected spy — all before the Vicar’s annual tea fête.
The stakes: If you make all the right choices, you’ll expose the spy and save Britain’s biscuit supply. Choose wrong, and it’s Game Over, old chap.''')
    decision1 = input("\nAre you ready? Y / N ? ").lower()
    if decision1 == "y":

        print('''
*******************************************************************************
        
    Scene 1: The Suspicious Scone
At the tea tent, Mrs. Dobbins offers you two scones. One is plain. The other has a mysterious green fleck.

Decision 1:
    A) Eat the green-flecked scone — “Can’t let good pastry go to waste!”
    B) Pretend to drop it for the dog — “Best not risk it.”
    C) Offer it to the Colonel — “He’s got a stronger constitution.”''')
        decision2 = input("Choose A B or C. ").lower()
        print('''
*******************************************************************************
        ''')
        if decision2 == "a":
            print("Oh dear… it was laced with experimental mustard gas. You immediately sprout a magnificent handlebar moustache and start reciting Shakespeare in German. The villagers faint.")
            import time
            time.sleep(3)
            print(f"{game_over}")
        elif decision2 == "b":
            print("The dog eats it, immediately howls “Heil!” and runs off. Poisoned scone averted.")
            import time
            time.sleep(3)
            print('''
*******************************************************************************
    
    Scene 2: The Cryptic Choir Practice
You overhear the village choir singing “Rule Britannia” backwards. Vicar Pimm gives you a knowing wink.

Decision 2:
    A) Sing along backwards.
    B) Confront the Vicar.
    C) Pretend to adjust the organ pipes while secretly recording the tune.''')

            decision3 = input("Choose A B or C. ").lower()
            print('''
*******************************************************************************
                    ''')
            if decision3 == "a":
                print(
                    "Your voice cracks spectacularly. The spy thinks you’re a traitor and hands you a coupon for free tea instead. Not what you were hoping for.")
                import time
                time.sleep(3)
                print(f"{game_over}")
            elif decision3 == "b":
                print(
                    "Vicar Pimm chuckles politely and locks you in the vestry for a lecture on choir ethics. By the time you escape, the spy is gone.")
                import time
                time.sleep(3)
                print(f"{game_over}")
            elif decision3 == "c":
                print("The recording reveals a coded message: “Meet at the duck pond at dusk.")
                import time
                time.sleep(3)
                print('''
*******************************************************************************
    
    Scene 3: The Duck Pond Showdown
It’s dusk. A shadowy figure waits by the water with a briefcase. You step closer and recognise them — it’s the Postmistress!
    
Decision 3:
    A) Salute and say, “Lovely evening for espionage, isn’t it?”
    B) Tackle her into the pond.
    C) Offer her a fresh, non-poisoned scone to gain her trust.''')

                decision4 = input("Choose A B or C. ").lower()
                print('''
*******************************************************************************
                            ''')
                if decision4 == "a":
                    print(
                        "The Postmistress nods, thinking you’re in on the plot. She hands you a rubber duck and waddles off, leaving the briefcase full of secret plans behind.")
                    import time
                    time.sleep(3)
                    print(f"{game_over}")
                elif decision4 == "b":
                    print("She laughs maniacally, flips you in instead, and swims away triumphantly with the briefcase. You emerge dripping, alone, with soggy trousers.")
                    import time
                    time.sleep(3)
                    print(f"{game_over}")
                elif decision4 == "c":
                    print("She cracks under the buttery pressure, confesses to being a German agent, and you save Britain’s biscuit morale.")
                    import time
                    time.sleep(3)
                    print("\nVICTORY! Tea, Queen, and Country are safe once more.")
                else:
                    print("CUNT!")
            else:
                print("CUNT!")
        elif decision2 == "c":
            print("The Colonel crunches it with gusto… and suddenly yodels uncontrollably for three hours. The secret spy escapes while everyone’s distracted.")
            import time
            time.sleep(3)
            print(f"{game_over}")
        else:
            print("CUNT!")
    else:
        print("\nOK BYE.")

while True:
    play_game()
    replay = input("\nFancy another round? Y / N?: ").strip().lower()
    if replay != "y":
        print("Cheerio! The Queen salutes your service.")
        break