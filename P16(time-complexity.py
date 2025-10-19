def myfunction(n):
    iteration=0
    for i in range(0,n+1):
        print("First Loop")
        iteration+=1
    print("Number of iterations is",iteration)
    

    j=1
    iter2=0
    while(j<=n+1):
        print("Second Loop")
        j=j*2
        iter2+=1
    print("Number of iterations is",iter2)
    

    iter3=0
    for i in range(0,100):
        print("Third Loop")
        iter3+=1
    print("Number of iterations is",iter3)

    print(f"Number of iterations for the three loops are {iteration}, {iter2} & {iter3}")
    print("Total number of iterations equals",iteration+iter2+iter3)
myfunction(5)