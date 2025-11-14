def menu():
    while True:
        # print('please enter your choice:\n1.add student\n2.view student\n3.search student\n4.update student\n5.delete student\n6.exit')
        x=int(input('\nplease enter your choice:\n1.add student\n2.view student\n3.search student\n4.update student\n5.delete student\n6.exit\n'))
        if x==1:
            add_student()
        elif x==2:
            view_students()
        elif x==3:
            search_student()
        elif x==4:
            update_student()
        elif x==5:
            delete_student()
        elif x==6:
            print('Thanks for using our application')
            break
        else:
            print('invalid choice')


li=[]
next_id=int(1)
def add_student():
    if len(li)>8:
        print('Student details cant be added ass the limit is reached')
        return      
    global next_id
    id=next_id
    name=input('please enter student name:')

    print('''please select the course from below listt\n1.CS\n2.ECE\n3.IT\n4.MECH\n5.CIVIL''')
    course_dict={1:'CS',2:'ECE',3:'IT',4:'MECH',5:'CIVIL'}
    try:
        course_input=int(input('please enter course number:'))
        if course_input in course_dict:
            c_name=course_dict[course_input]
        else:
            print('invalid choice')
            return
    except ValueError:
        print('invalid choice' )
        return
    marks=int(input('please enter marks:'))


    li.append([id,name,c_name,marks])

    next_id+=1
    print('----------------Student details added successfully-----------------')
    # print('add studetn succefully................\n/////////')




def view_students():
    if len(li)==0:
        print('No student records to display')
        return 
    else:
        print('---------------all student records as follows------------------')
        for i in li:
            print(i,end='\n')
    # print('view students succefully................\n/////////')





def search_student():
    if len(li)==0:
        print('No student records to search')
        return
    else:
        try:
            id_to_search=int(input('please enter student id:'))
            if id_to_search==li[id_to_search-1][0]:
                print(f'-------------details fo student with {id_to_search} id as follows:-----------------')
                print(li[id_to_search-1])
            else:
                print('student not found')
                return
        except (ValueError,TypeError,NameError,SyntaxError,ZeroDivisionError,IndexError,KeyError,AttributeError):
            print('invalid input')
            return
    # print('search students succefully................\n/////////')






def update_student():
    if len(li)==0:
        print('No student records to update')
        return
    else:
        id_to_update=int(input('please enter student id:'))
        if id_to_update==li[id_to_update-1][0]:
            print('please choose what to update:\n1.course\n2.marks')
            to_update=int(input('please enter your choice:'))
            if to_update==1:
                print('''please select the new course from below listt\n1.CS\n2.ECE\n3.IT\n4.MECH\n5.CIVIL''')
                course_dict={1:'CS',2:'ECE',3:'IT',4:'MECH',5:'CIVIL'}
                course_input=int(input('please enter course number:'))
                li[id_to_update-1][2]=course_dict[course_input]
                print('details updated succefully \nNew details as follows')
                print(li[id_to_update-1])
            elif to_update==2:
                marks=input('please enter new marks:')
                li[id_to_update-1][3]=marks
                print('Details updated successfully\nNew details as follows:')
                print(li[id_to_update-1])
            else:
                print('invalid choice')
        else:
            print('student not found')
            return
    # print('update students succefully................\n/////////')



def delete_student():
    if len(li)==0:
        print('No student records to delete')
        return
    else:
        id_to_delete=int(input('please enter student id to delete:'))
        if id_to_delete==li[id_to_delete-1][0]:
            del li[id_to_delete-1]
            print('Student details deleted successfully')
            print('updated students list as follows:')
            for i in li:
                print(i,end='\n')
                
        else:
            print('student not found')
            return
    # print('delete students succefully................\n/////////')


# def exit():
#     print('Thanks for using our application')
#     exit()

menu()

