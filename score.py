score=int(input("Enter you score:"))
time=bool(input("Submited on time? (T/F):"))
if(time==True):
    score+=5
    print("Score:",score)
    if(score>=60):
        print("Pass")
    else:
        print("Fail")
else:
    print("You failed to submit on time.")