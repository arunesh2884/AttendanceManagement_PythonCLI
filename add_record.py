import mysql.connector
conn=mysql.connector.connect(host='localhost',user='root',password='1234',database='class')

def test():
    print('connection passed...')

def new_rec():

    print('\n \n *****Enter student details***** \n')

    #----reading ur details
    
    reg_no=input('enter the register number:')
    roll_no=input('enter the Roll No.: ')
    name=input('enter your name:')
    email=input('enter your email id :')


    #-----SQL Query to Insert new record---

    query="""INSERT INTO class VALUES(%s,%s,%s,%s)"""

    c=conn.cursor()
    c.execute(query, (reg_no,roll_no,name,email))
    print('\n New Record has been updated to the DATABASE successfully....')
    conn.commit()



def newtoall():

    print('\n \n *****Enter student details***** \n')

    #----reading ur details
    
    reg_no=input('enter the register number:')
    roll_no=input('enter the Roll No.: ')
    name=input('enter your name:')
    email=input('enter your email id :')


    #-----SQL Query to Insert new record---
    clas="""INSERT INTO class VALUES(%s,%s,%s,%s)"""
    querys=["""INSERT INTO 22c010 VALUES(%s,%s)""",
    """INSERT INTO 22c020 VALUES(%s,%s)""",
    """INSERT INTO 22c030 VALUES(%s,%s)""",
    """INSERT INTO 22c040 VALUES(%s,%s)""",
    """INSERT INTO 22c050 VALUES(%s,%s)""",
    """INSERT INTO 22c060 VALUES(%s,%s)"""]

    c=conn.cursor()
    c.execute(clas, (reg_no,roll_no,name,email))
    for i in querys:
        c.execute(i, (reg_no,name))
        conn.commit()
    else:
        print('\n New Record has been updated to the DATABASE successfully....')

   


def newtoall_dev():

    reg_no=input('enter the register number:')
    roll_no=input('enter the Roll No.: ')
    name=input('enter your name:')
    email=input('enter your email id :')


    c=conn.cursor()
    query="show tables"
    c.execute(query)
    
    tables=c.fetchall()

    
    #print(tables)
    def strn(n):
        return str(n[0])
    

    for i,j in zip(tables,range(len(tables))) :
        if strn(i)=='class':
            query1="INSERT INTO "+ strn(i)+ " VALUES(%s,%s,%s,%s)"
            c.execute(query1, (reg_no,roll_no,name,email))
            conn.commit()
        else:
            query2="INSERT INTO "+ strn(i) + " (reg_no,name) VALUES(%s,%s)"
            c.execute(query2,(reg_no,name))
            conn.commit()
            
        
    print('\n New Record has been updated to the DATABASE successfully....')

    
    
      
    







