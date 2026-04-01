pq = []

while True:
    print("\n1.Insert")
    print("2.remove")
    print("3.display")
    print("4.exit")
    choice = int(input("Enter choice: "))
    
    if choice ==1:
        element = input("Enter element: ")
        priority = int(input("Enter priority: "))
        pq.append((priority,element))
        pq.sort()
        print("Inserted")
        
    elif choice == 2:
        if pq == []:
            print("Queue is empty")
        else:
            item = pq.pop(0)
            print("Removed:",item[1])
        
    elif choice == 3:
        if pq == []:
            print("Queue is empty")
        else:
                print("priority Queue:")
                for p,e in pq:
                    print(e, "-priorty:",p)
                    
    elif choice == 4:
        print("program ended")
        break
    
    else:
        print("Invalid choice")
        