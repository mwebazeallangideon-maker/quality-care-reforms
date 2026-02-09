names=input('Enter name separated by comma: ').title().split(',')
visit_categories=input('Enter visit category separated by comma: ').split(',')
dates=input('Enter date separated by comma: ').split(',')

message='''Dear {},\n
This is a reminder to bring your child for;
{} to avoid missed doses. It is scheduled for {}.
Thank you for choosing this clinic.'''

for name,visit_category,date in zip(names,visit_categories,dates):
    print(message.format(name,visit_category,date))
