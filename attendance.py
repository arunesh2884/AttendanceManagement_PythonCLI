import mysql.connector
conn=mysql.connector.connect(host='localhost',user='root',password='1234',database='class')

course={1:'22ma110',2:'22ph120',3:'22ch130',4:'22eg140',5:'22es150',6:'22cs160'}



def take():
    print(10 * "*", "select the course ", 10 * "*")
    print("[1] calculus for engineer - 22MA110")
    print("[2] physics - 22PH120")
    print("[3] chemistry - 22CH130")
    print("[4] Technical English - 22EG140")
    print("[5] Engineering Exploration - 22ES150")
    print("[6] Foundations of computer programings - 22CS160")

    sub_choice = int(input("Enter Choice: "))
    #cource_menu()
    
    
    query="""SELECT reg_no,name FROM class"""
    print()
    date = input('enter the Date in Formate "YYYY_MM_DD":')

    addcolm="AlTER TABLE "+ course[sub_choice] +" ADD " + date + " char(1) default 'a'" 
    
    #print(addcolm)
    #query="""INSERT INTO class VALUES(%s,%s,%s,%s)"""
   

    c=conn.cursor()
    c.execute(query)
    lst=c.fetchall()
    c.execute(addcolm)
    

    #print(lst)
    
    absents=[]
    print("\n \n enter 'p'- for Present    'a'- for Absent \n")
    print("reg_no       name            status")
    for i in lst: 
        print(i[0],end='    ')
        print(i[1],end='    ')


        status=input()
        '''
        while True:
            try:
                if status in ['p','a']:
                    break
                else:
                    str(1)
            except ValueError:
                print("Invalid Entry. Enter p-for present/ a-for absent \n Try Again")
                status=input()
        exit
        '''

        update_staus="update "+course[sub_choice]+" set "+date+"= %s where reg_no= %s"
        c=conn.cursor()
        c.execute(update_staus,(status,i[0]))
        conn.commit()
        
        if status=='a':
            absents.append(i)
    else:
        
        print('\n','*'*8,'absentees names','*'*8)
        print("reg_no           name      ")
        for i in absents:
            print(i[0],end='    ')
            print(i[1],end='  \n')



            


        

        
    
    

        
    
    

