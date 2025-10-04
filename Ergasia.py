
from operator import xor
import random

# Συνάρτηση δημιουργίας δυαδικού μηνύματος k δυφίων.
def createSequence(k): 
    sequence = []
    for x in range(k):
        digit = random.random()
        if digit > 0.5:
            sequence.append('1')
        else:
            sequence.append('0')
    sequence_str = ''.join(sequence)
    return sequence_str

#Ελέγχει εάν ο αριθμός P που δίνεται από τον χρήστη είναι έγκυρος. 
def is_binary(string):
    return all(char in '01' for char in string) and bool(string)

# Η συνάρτηση για να εισάγει ο χρήστης το P.
def giveP():
    while True:      
        P=input("Παρακαλώ εισάγετε ένα έγκυρο P: ")
        if is_binary(P) and len(P) >= 2 and P[0]=='1' and P[-1]=='1':
            return P

#Συνάρτηση που χρησημοποιείται για να εκτελεί τις πράξεις xor
def xor_binary(bin1, bin2):
    xor_result = int(bin1, 2) ^ int(bin2, 2)
    return format(xor_result, f'0{len(bin1)}b')

#Συνάρτηση υπολογισμού του FCS στον μεταδότη
def calculateFCSOnTransmitter(P, sequence):
    k = len(sequence)
    n = len(P) + k - 1
    sequence += '0' * (len(P) - 1)  

    dividend = sequence[:len(P)] 
    #print(dividend)
    endIndex = len(P)

    while endIndex < len(sequence):
        if dividend[0] == '1':
            dividend = xor_binary(dividend, P)
        else:
            dividend = xor_binary(dividend, '0' * len(P))  

        dividend = dividend[1:]  
        
        if endIndex < len(sequence):  
            dividend += sequence[endIndex]
            endIndex += 1
        # print(dividend)
    
    first_one = dividend.find('1')
    if first_one != -1 and len(dividend) - first_one == len(P):
         if dividend[0] == '1':
             dividend = xor_binary(dividend, P)
         else:
             dividend = xor_binary(dividend, '0' * len(P))
    # print(dividend[-(n-k):])
    return dividend[-(n-k):]
       
# #Συνάρτηση ελέγχου στον αποδέκτη για τον εντοπισμό σφαλμάτων στα μεταδιδόμενα μηνύματα 
def checkOnReceiver(P, sequence, FCS):
    k = len(sequence)
    n = len(P) + k - 1
    sequence = sequence + FCS 

    dividend = sequence[:len(P)]  
    endIndex = len(P)

    while endIndex < len(sequence):
        if dividend[0] == '1':
            dividend = xor_binary(dividend, P)
        else:
            dividend = xor_binary(dividend, '0' * len(P)) 

        dividend = dividend[1:]  

        if endIndex < len(sequence): 
            dividend += sequence[endIndex]
            endIndex += 1


    first_one = dividend.find('1')
    if first_one != -1 and len(dividend) - first_one == len(P):
         if dividend[0] == '1':
             dividend = xor_binary(dividend, P)
         else:
            dividend = xor_binary(dividend, '0' * len(P))
    
    remainder = dividend[-(len(P) - 1):]  
    return 1 if remainder != '0' * (len(P) - 1) else 0  




    
#Συνάρτηση που προσομοιώνει την μετάδοση σε κανάλι με πιθανότητα σφάλματος.
def transmitThroughNoisyChannel(sequence, BER):
    sequence = list(sequence) 

    for i in range(len(sequence)):  
        if random.random() < BER:  
            sequence[i] = '1' if sequence[i] == '0' else '0'
    return "".join(sequence)


# P = '1011'
# sequence='11010011101100'

# FCS = calculateFCSOnTransmitter(P,sequence)

# Παραδεiγματα λειτουργίας του προγράμματος
######################################################################################################################################################
P = '110101'
sequence='1010001101'
BER = 0
FCS = calculateFCSOnTransmitter(P,sequence)
print("Για P='110101' ,sequence='1010001101' χωρίς BER (BER=0), το FCS είναι: "+FCS)


P = '1101'
sequence='100100'
BER = 0
FCS = calculateFCSOnTransmitter(P,sequence)
print("Για P='1101' ,sequence='100100' χωρίς BER (BER=0), το FCS είναι: "+FCS)

P = '1011'
sequence='11010011101100'
BER = 0
FCS = calculateFCSOnTransmitter(P,sequence)
print("Για P='1011' ,sequence='11010011101100' χωρίς BER (BER=0), το FCS είναι: "+FCS)
######################################################################################################################################################
# print("Παράδειγμα εισαγωγής P από τον χρήστη και έλεγχος 5 ακολουθειών bits των μήκος(P)+10 bits , με BER 10^-2.")
# P = giveP()
# for i in range(5):
#     sequence = createSequence(len(P)+10)
#     BER = 0.01
#     FCS = calculateFCSOnTransmitter(P,sequence)
#     received = transmitThroughNoisyChannel(sequence,BER)
#     flag = checkOnReceiver(P,received,FCS)
#     if flag==True:
#         print('Εντοπίστικε σφάλμα. Αρχική ακολουθία: '+sequence+' Μετά την μετάδοση: '+ received)
#     else:
#         print("Το μήνυμα μεταδόθηκε χωρίς σφάλμα.")
######################################################################################################################################################
#Παράδειγμα εργασίας με εύρεση ποσοστών
# P = '110101'
# k=20
# BER = 0.001
# numberOfTransmittedMesseges = 1000000
# numberOfMessagesTransmittedWithError = 0
# numberOfMessagesWithErrorDetectedByCRC = 0
# numberOfMessagesTransmittedWithErrorAndNotFoundByCRC = 0
# for i in range(numberOfTransmittedMesseges):
#     sequence = createSequence(k)
#     FCS = calculateFCSOnTransmitter(P,sequence)
#     received = transmitThroughNoisyChannel(sequence,BER)
#     flag = checkOnReceiver(P,received,FCS)
#     if sequence != received:
#         numberOfMessagesTransmittedWithError +=1
#     if flag==1:
#        numberOfMessagesWithErrorDetectedByCRC +=1 
#     if sequence!=received and flag==0:
#        numberOfMessagesTransmittedWithErrorAndNotFoundByCRC +=1
# print(numberOfMessagesTransmittedWithError)
# print(numberOfMessagesWithErrorDetectedByCRC)
# print(numberOfMessagesTransmittedWithErrorAndNotFoundByCRC)
# errorPercentage = numberOfMessagesTransmittedWithError / numberOfTransmittedMesseges * 100
# errorFoundByCRCPercentage = numberOfMessagesWithErrorDetectedByCRC / numberOfMessagesTransmittedWithError * 100
# errorNotFoundByCRCPercentage = numberOfMessagesTransmittedWithErrorAndNotFoundByCRC / numberOfMessagesTransmittedWithError * 100
# print('Το ποσοστό μηνυμάτων που μεταδόθηκαν με σφάλμα είναι : '+str(errorPercentage)+'%')
# print('Το ποσοστό μηνυμάτων που μεταδόθηκαν με σφάλμα και ανιχνεύθηκαν από το CRC είναι : '+str(errorFoundByCRCPercentage)+'%')
# print('Το ποσοστό μηνυμάτων που μεταδόθηκαν με σφάλμα και δεν ανιχνεύθηκαν από το CRC είναι : '+str(errorNotFoundByCRCPercentage)+'%')



        






