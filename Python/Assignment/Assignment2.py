
def splitIntoWords(sentence):
    ''' This function gets user input and split sentence by space'''
    return sentence.split(' ')


str1 = "Hi, I am Anbunithi. I have 12 years of experience in IT and currently work in infrastructure testing."
#print("Sentence split by Space : ",splitIntoWords(str1))


def findSumAndMultiple(num):
    '''This function gets user input and sum of the value and multiple the values'''
    sum_value = 0
    multiplication_value=1
    for value in range(1,num+1):
        sum_value += value
        multiplication_value = multiplication_value*value
    return sum_value,multiplication_value   

print(findSumAndMultiple(7))
         
