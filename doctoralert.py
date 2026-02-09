max_review_waiting_time=20
max_immunization_waiting_time=95

while True:
    print('\n---Waiting time monitor---')
    print('1.Register waiting time')
    print('2. Exit')
    choice=input('Choose an option(1/2): ')
    if choice=='1':
        visit_category=input('Enter visit_category(review/immunization): ')
        waiting_time=int(input('Enter waiting time in minutes: '))
        if visit_category=='review':
            if waiting_time>max_review_waiting_time:
                print('Reminder!!! Review patients are waiting too long')
                print('Please speed up consultation to improve quality of service')
            else:
                print('Good job! Review patients are being seen on time.')
        if visit_category=='immunization':
            if waiting_time>max_immunization_waiting_time:
                print('Reminder!!! Immunization clients are missing out on free consultation')
                print('Please prioritize them to increase patient numbers')
            else:
                print('Immunization clients are being handled effectively')
    if choice=='2':
        print('Monitoring stopped! Thank you for improving service delivery')
        break
