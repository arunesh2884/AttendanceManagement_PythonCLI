
import os  #---- for windows
#-----importing moduldes
import add_record 
import percentage
import attendance
# 1) ------TITLE--------

def title_bar():
 # for windows

    # title of the program

    print("\t**********************************************")
    print("\t*********** Attendance Maintenace ***********")
    print("\t**********************************************")


# 2) -----MAIN MENU FUNCTION-------


def mainmenu():
    title_bar()
    print()
    print(10 * "*", "WELCOME MENU", 10 * "*")
    print("[1] add new record")
    print("[2] take attendance")
    print("[3] attendance percentage")
    print("[4] view records")
    print("[5] Auto Mail")
    print("[6] Quit")


    while True:
        try:
            choice = int(input("Enter Choice: "))

            if choice == 1:
                choice_1()
                break
            elif choice == 2:
                choice_2()
                break
            elif choice == 3:
                choice_3()
                break
            elif choice == 4:
                choice_4()
                break
            elif choice == 5:
                dev()
                break
                mainMenu()
            elif choice == 6:
                print("Thank You")
                break
            else:
                print("Invalid Choice. Enter 1-6")
                mainmenu()
        except ValueError:
            print("Invalid Choice. Enter 1-6\n Try Again")
    exit


#3) choice_1 % add new record

def choice_1():
    add_record.newtoall_dev()
    mainmenu()

#3) choice_2 % take attendance

def choice_2():
    attendance.take()
    mainmenu()

#4) choice_3 % 

def choice_3():
    percentage.vw_percent()
    mainmenu()

def choice_4():
    percentage.vw_rec()
    mainmenu()


def dev():
    print('\n ********Sorry,This module is yet to be developed*******\n')
    mainmenu()



mainmenu()
