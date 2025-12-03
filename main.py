#Write a Python program to find the sum and average of the list. The average of the list is defined as the sum of the elements divided by the number of the elements. 
# Also, find the largest and the smallest number in the list.
my_list_1 = [3, 5 , 7 , 9]
print(max(my_list_1))
print(min(my_list_1))
sum_of_values = 0
for i in my_list_1:
    sum_of_values += i
print(sum_of_values)
average_of_list = sum_of_values/len(my_list_1)
print(average_of_list)