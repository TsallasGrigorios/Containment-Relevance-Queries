
import sys
import time

def do_array(filename):         #diabazoume to transactions.txt kai ta apothikeoume se enan pinaka 
    transactions=[]
    infile1 = open(filename, "r")
    for line in infile1:
        entry=eval(line.strip())
        transactions.append(entry)
    return transactions

def questions_inputfile(filename):  #bazei se enan pinaka ola ta periexomena tou queries.txt 
    questions=[]
    infile1 = open(filename, "r")
    for line in infile1:
        query=eval(line.strip())
        questions.append(query)
    return questions

def merge_union(lists): #kanoume merge tis listes gia p.x [[3,2],[4,9]] και [[3,5],[5,6]]-> [[3,7],[4,9],[5,6]]
    if not lists:
        return []

    
    result = lists[0][:]
    for lst in lists[1:]:
        i = j = 0
        temp = []
        while i < len(result) and j < len(lst):
            if result[i][0] == lst[j][0]: 
                
                temp.append((result[i][0], result[i][1] + lst[j][1]))
                i += 1
                j += 1
            elif result[i][0] < lst[j][0]:
                temp.append(result[i])
                i += 1
            else:
                temp.append(lst[j])
                j += 1

       
        while i < len(result): #prosthetei ta ipoloipa
            temp.append(result[i])
            i += 1
        while j < len(lst):#antistoixa
            temp.append(lst[j])
            j += 1

        result = temp
    return result

def occ(object_i,array_t): #poses fores emfanizetai to i se mia sinnalagh
    counter=0
    for item in array_t:
        if item==object_i:
            counter+=1

    return counter

def trf(object_i,array_T): #poses sinnalages exoun to i mesa 
    counter = 0
    for transaction in array_T:
        if object_i in transaction:
            counter += 1
    return counter


#def rel(array_t,question,array_T):      
    #result=0
    #length=len(array_T)
    #for item in question:
        #occ_result=occ(item,array_t)
        #trf_result=trf(item,array_T)
        #if trf_result!=0:
            #result=result+(occ_result*length/trf_result)
    #return result

def inverted(transactions): #inverted file
    inverted_index={}
    for i in range (len(transactions)):
        transaction=transactions[i]
        for item in set(transaction):
            occ_result=occ(item,transaction) #ipologizoume to occ se kathe item 
            if item not in inverted_index:
                inverted_index[item]=[]
            inverted_index[item].append((i,occ_result)) #kai ta bazoume stin lista mas [transaction, kai poses fores einai to item sto transaction ]
    
    for item in inverted_index:#taksinomoume me bash to transaction
        inverted_index[item].sort(key=lambda x: x[0])
    return inverted_index

def second_index(transactions): #h deuterh domh pou zhththike 
    index={}
    length=len(transactions)
    for i in range (length):
        transaction=transactions[i]
        for item in set(transaction):
            if item in index :
                continue
            else:
                trf_result=trf(item,transactions) #ipologizoume to trf 
                if trf_result!=0:
                    trf_result=length/trf_result #kanoume thn diairesh  |T|/trf(i,T)
                    if item not in index:
                        index[item]=[]
                    index[item]=trf_result #gia kathe item antistixoume to  |T|/trf(i,T)
    return index

def write_invfile(filename, transactions): #grafoume sto arxeio 
    inv_index = inverted(transactions)  
    second = second_index(transactions)

    with open(filename, 'w') as f:
        for item in sorted(inv_index.keys()):
            helper = second[item]
            occ_list = []
            for tid, occ in inv_index[item]:
                occ_list.append([tid, occ])
            f.write(f"{item}: {helper}, {occ_list}\n")

def relevance_query(questions, k, inverted_index, second_index,qnum):
    start = time.perf_counter()
    if qnum>=0: #gia mia erwthsh
        lists = []
        for obj in questions[qnum]:
            if obj in inverted_index:
                lists.append(inverted_index[obj]) #gia ola ta item pairnoume tis listes me ta transactions kai tis emfaniseis
  
        merged = merge_union(lists) #enwnoume oles tis listes se mia 
        
        result = []
        for id, occ in merged:
            rel_score = 0
            for obj in questions[qnum]:
                if obj in inverted_index:
                    
                    for t, occ_i in inverted_index[obj]:
                        if t == id:
                            rel_score += occ_i * second_index[obj]#ipologizoume to rel 
                            break
            result.append([rel_score,id]) #bazoume sta apotelesmata rel kai antistoixo id 

        result.sort(reverse=True)
        
        if k < len(result):     
            print("Inverted File result:")
            print(result[:k]) #ta prwta k
            end = time.perf_counter()
            print(f"Inverted File computation time= {end - start} seconds")
            return result[:k]
        else: #an to k einai megalitero apo to plithos apotelesmatwn 
            print("Inverted File result:")
            print(result) #ola 
            end = time.perf_counter()
            print(f"Inverted File computation time= {end - start} seconds")
            return result
        
    else: #gia oles tis erwtiseis kanoume thn idia douleia mia-mia 
        all_result=[]
        for query in questions:
            lists = []
            for obj in query:
                if obj in inverted_index:
                    lists.append(inverted_index[obj])
        
            merged = merge_union(lists)
    
            result = []
            for id, _ in merged:
                rel_score = 0
                for obj in query:
                    if obj in inverted_index:

                        for t, occ_i in inverted_index[obj]:
                            if t == id:
                                rel_score += occ_i * second_index[obj]
                                break
                result.append([rel_score,id])

            result.sort(reverse=True)
            
            
            if k < len(result):
                all_result.append(result[:k])
            else:
                all_result.append(result)
        end = time.perf_counter()
        print(f"Inverted File computation time= {end - start} seconds")
        return all_result      

    
    
def naive(questions, k, transactions, second_index,qnum):
    start = time.perf_counter()
    if qnum>=0:
        result = []
        for tid in range(len(transactions)):
            transaction = transactions[tid]
            rel_score = 0
            for obj in questions[qnum]:
            
                count = 0
                for item in transaction:
                    if item == obj:
                        count += 1
                if obj in second_index:
                    rel_score += count * second_index[obj]
            if rel_score > 0:
                result.append([ rel_score,tid])

    
        result.sort(reverse=True) #kanoume sort me bash to rel me fthinousa seira 


        if k < len(result):
            print("Naive Method result:")
            print(result[:k]) #gia k apotelesmata
            end = time.perf_counter()
            print(f"Naive File computation time= {end - start} seconds")
            return result[:k]
        else: #an k>plithos apotelesmatwn
            print("Naive Method result:")
            print(result)
            end = time.perf_counter()
            print(f"Naive File computation time= {end - start} seconds")
            return result
        
    else: #gia oles tis erwtiseis 
        all_results=[]
        for query in questions:
            result = []
            for tid in range(len(transactions)):
                transaction = transactions[tid]
                rel_score = 0
                for obj in query:
                    count = 0
                    for item in transaction:
                        if item == obj:
                            count += 1
                    if obj in second_index:
                        rel_score += count * second_index[obj]
                if rel_score > 0:
                    result.append([ rel_score,tid])
           
            result.sort(reverse=True)
            if k < len(result):
                all_results.append(result[:k])
            else:
                all_results.append(result)
        end = time.perf_counter()
        print(f"Naive Method computation time= {end - start} seconds")
        return all_results



if len(sys.argv) != 6:
        print("Usage: python part1.py transactions.txt queries.txt qnum method k")
        sys.exit(1)

transactions_txt, queries_txt,qnum,method ,k= sys.argv[1], sys.argv[2],sys.argv[3], sys.argv[4],sys.argv[5]

transactions = do_array(transactions_txt)
questions = questions_inputfile(queries_txt)



inv_index = inverted(transactions)
second_idex = second_index(transactions)

write_invfile("invfileocc.txt", transactions)

qnum=int(qnum)
k=int(k)
if method=="-1":
    naive(questions, k, transactions, second_idex,qnum)
    relevance_query(questions, k, inv_index, second_idex,qnum)
elif method=="0":
    naive(questions, k, transactions, second_idex,qnum)
elif method=="1":
    relevance_query(questions, k, inv_index, second_idex,qnum)
else:
    print("qnum must be -1,0,1")

