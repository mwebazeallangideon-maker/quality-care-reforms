review_waiting_time=[]
immunization_waiting_time=[]
while True:
    print('\n---Waiting time---')
    print('1. Register waiting time')
    print('2. View waiting lists')
    print('3. Exit')
    choice=input('Choose an option(1/2/3): ')
    if choice =='1':
        visit_category=input('Enter visit_category(review/immunization): ')
        if visit_category=='review':
            time=int(input('Enter waiting time: '))
            review_waiting_time.append(time)
            print(f'{time} added to review. Position:{len(review_waiting_time)}')
        else:
            time=int(input('Enter waiting time: '))
            immunization_waiting_time.append(time)
            print(f'{time} added to immunization. Position:{len(immunization_waiting_time)}')
    elif choice=='2':
        print('Review_waiting_time list:',review_waiting_time)
        print('Immunization_waiting_time list:',immunization_waiting_time)
    elif choice=='3':
        print('System closed. Thank you')
        break
    else:
        print('Invalid choice')
    


