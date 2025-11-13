
def splitIntoWords(sentence):
    # This function gets user input and split sentence by space'
    return sentence.split(' ')



str2 = input("Tell about yourself:")
print("Sentence split by Space : ",splitIntoWords(str2))

str1 = "Hi, I am Anbunithi. I have 12 years of experience in IT and currently work in Cloud infrastructure testing."
print("Sentence split by Space : ",splitIntoWords(str1))



def findSumAndMultiple(num):
    #This function takes a number and returns the sum and multiple of all values from 1 to num.
    sum_value = 0
    multiplication_value = 1
    for value in range(1,num+1):
        sum_value += value
        multiplication_value = multiplication_value*value
    return sum_value,multiplication_value   

num = input("Please enter the number to perform sum and multiple ")
print(findSumAndMultiple(num))
sum,Multiple=findSumAndMultiple(num)
print(f"sum of values from 1 to {num} : {sum}, multiple of values from 1 to {num} : {Multiple}")
         
