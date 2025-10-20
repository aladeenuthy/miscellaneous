i= 0
k=1
while True:
    command = input("> ").lower()

    if command == "start" and i==0:
        print("Car started")
        i += 1
        k = 0
    elif command == "start" and i>0:
        print('car has already started')
        k = 0
    elif command == "stop" and k ==0 :
        print("Car stopped")
        k += 1
        i = 0
    elif command == "stop" and k >0:
        print("car has already stopped")
        i = 0
    elif command == "quit":
        break
    elif command == "help":
        print("""
start - to start
stop - to stop
quit - to exit
        
        """)
    else:
        print("Sorry,i don't understand")






