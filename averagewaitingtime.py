import function as f
Review_waiting_time_list= [3, 27, 4, 29, 30, 38, 3, 13]
Immunization_waiting_time_list= [102, 120, 54, 109, 91]

average_review=f.average(Review_waiting_time_list)
average_immunization=f.average(Immunization_waiting_time_list)

print('Average review waiting time:',average_review)
print('Average immunization waiting time:',average_immunization)
