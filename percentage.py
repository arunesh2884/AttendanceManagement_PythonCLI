#---- to establish connection to MySql_SERVER -----

import mysql.connector
conn=mysql.connector.connect(host='localhost',user='root',password='1234',database='class')
c=conn.cursor()

def vw_percent():

    #getting reg_no whose attendance percent is to be shown
    print()
    #fetching data
    reg_no=input('enter your reg_no :')
    query="show tables"
    c.execute(query)
    tables=c.fetchall()
    
    #print(tables)
    #calculating attendance percentage  logic:(total no 'p'/total no columns)
    for i in tables:
        if i[0] =='class':
            continue
        else:
            query1="select * from "+i[0]+" where reg_no= %s"
            c.execute(query1,[reg_no])
            rec=c.fetchall()
            tl=-2
            np=0
            for j in rec[0]:
                tl+=1
                if j == 'p' : 
                    np+=1
            print(f'Total no.of class: {tl}, no.of present: {np}')
            print("percentage of attendance in", i[0] ,"is: ",((np/tl)*100),'\n')



def vw_rec():

    #retriving data from database and storing it in variable 'rec'

    query="SELECT * FROM class"
    c.execute(query)
    rec=c.fetchall()

    #printing retrived datas

    print('\n  reg_no      roll_no    name            email_id \n')
    for i in rec:
        for j in range(len(i)):
            print(i[j],end='     ')
        else:
            print('\n')
    


