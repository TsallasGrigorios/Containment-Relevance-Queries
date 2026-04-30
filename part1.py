
import sys
import time
def merge_intersection(lists): #ginetai to merge twn listwn 
        if not lists:
            return []

        result = lists[0]
        for lst in lists[1:]:
            i = j = 0
            temp = []
            while i < len(result) and j < len(lst):
                if result[i] == lst[j]:
                    temp.append(result[i])
                    i += 1
                    j += 1
                elif result[i] < lst[j]:
                    i += 1
                else:
                    j += 1
            result = temp
            if not result:
                break
        return result
def do_array(filename):          #diabazoume to transactions.txt kai ta apothikeoume se enan pinaka 
    transactions=[]
    infile1 = open(filename, "r")
    for line in infile1:
        entry=eval(line.strip())
        transactions.append(entry)
    return transactions
def naive(questions,transactions,qnum):
    start = time.perf_counter()
    results=[]

    if qnum>=0:                            
        result=[]
        for i,transaction in enumerate(transactions):
            all_found = True
            for item in questions[qnum]:  #asxoloumaste mono me thn erwthsh qnum 
                if item not in transaction: # ean den iparxei estw ena antikeimeno proxwrame sthn epomenh erwthsh 
                    all_found = False
                    break
            if all_found:
                result.append(i)
        print("Naive Method result:")
        print(set(result))
    else:          #to idio gia oles tis erwthseis mia-mia 
        for question in questions:
            result=[]
            for i,transaction in enumerate(transactions):
                all_found = True
                for item in question:
                    if item not in transaction:
                        all_found = False
                        break
                if all_found:
                    result.append(i)
            results.append(result)

    end = time.perf_counter()
    print(f"Naive Method computation time = {end - start} seconds")
    return results

def sigfile_array(transactions):
    
    sigfile = []
    
    for transaction in transactions:
        signature = 0
        for item in set(transaction):  # kanoume OR se ola ta antikeimena kathe sinnalaghs 
            signature |= (1 << item)  #afou ta exoume kanei olisthisi dhladh ean item=3 tote tha finei tha paei sthn thesh 3 =1000
        sigfile.append(signature)
    
    with open("sigfile.txt", "w") as f: #grafoume sto arxeio sigfile ola ta dedomena apo thn kainourgia domh
        for sig in sigfile:
            f.write(f"{sig}\n")
    return sigfile

def exact_signature_file(questions,sigfile,qnum):
    start = time.perf_counter()
    results = []
    if qnum>=0:
        result=[]
        query_sig = 0
        for item in set(questions[qnum]):
            query_sig |= (1 << item) #kanoume thn idia diadikasia , opws sta transactions 
            
        
        i = 0
        for sig in sigfile:
            if (sig & query_sig) == query_sig: #theloume na doume an iparxei to query sto transaction ara ta kanoume and kai an exoume 
                result.append(i)               #to query mas san apotelesma shmainei oti iparxei giati ta 1 bit einai energopoihmena 
            i += 1
        print("Signature File result:")
        print(set(result))    
    else:         # h idia diadikasia gia ola ta queries 
        for query in questions:
            query_sig = 0
            result=[]
            for item in set(query):
                query_sig |= (1 << item)
            
        
            i = 0
            for sig in sigfile:
                if (sig & query_sig) == query_sig:
                    result.append(i)
                i += 1
            results.append(result)    

    end = time.perf_counter()
    print(f"Signature File computation time = {end - start} seconds")
    return results


def bitslice_dict(transactions):
    
    bitslice = {}  
    id = 0
    
    for transaction in transactions:
        for item in set(transaction):  
            if item not in bitslice:
                bitslice[item] = 0
            bitslice[item] |= (1 <<id)  # h olisthisi einai san 2^id  kai OR giati theloume prosthesh
        id += 1           #id tou kathe transaction
    with open("bitslice.txt", "w") as f: #grafoume ta periexomena tou dict me thn seira 
        for item in sorted(bitslice):
            f.write(f"{item}: {bitslice[item]}\n")  
    return bitslice

def exact_bitslice_signature_file(questions, bitslice ,qnum):
    num_transactions = len(transactions)
    start = time.perf_counter()
    all_results = []
    all_1=(1 << num_transactions) - 1 # ftiaxnoume ena arithmo p.x 111111111 ola 1 giati xrhsimopoioume and na doume poia bit tha ginoun 0 
    if qnum>=0:
        result_bitmap =all_1
        for item in set(questions[qnum]):
            if item in bitslice:
                result_bitmap &= bitslice[item] #midenizei ths theseis opou ta items den iparxoun 
            else:
                result_bitmap = 0
                break
        
        results = []
        bitmap = result_bitmap
        for txn_id in range(num_transactions): #kanoume slide ta bits ena ena kai ean einai 1 ta bazoume sto result ean oxi proxwrame
            if bitmap & 1:
                results.append(txn_id)
            bitmap >>= 1
        print("Bitsliced Signature File result:")
        print(set(results))    
    else:    # h idia diadikasia gia ola ta queries 
        
        for query in questions:
        
            result_bitmap =all_1
            for item in set(query):
                if item in bitslice:
                    result_bitmap &= bitslice[item]
                else:
                    result_bitmap = 0
                    break
        
            results = []
            bitmap = result_bitmap
            for txn_id in range(num_transactions):
                if bitmap & 1:
                    results.append(txn_id)
                bitmap >>= 1

            all_results.append(results)
    end = time.perf_counter()

    print(f"Bitsliced Signature File computation time = {end - start} seconds")
    return all_results

def inverted_file(transactions):
    max_item_id = max(max(transaction) for transaction in transactions) #xrhsimopoihsa pinaka anti gia dict 
    inverted_file = [[] for _ in range(max_item_id + 1)]                #kai ton arxikopoihsa na exei megethos isa me auto ton transactions 
    id = 0                                                              # wste otan kanw inverted file[23] na pairnw to 23 transaction
    
    for transaction in transactions:
        for item in set(transaction):   #bazoume se kathe item mia lista apo id twn  transactions pou iparxoun 
            inverted_file[item].append(id) 
        id=id+1
    
    with open("invfile.txt", "w") as f:  #grafoume ola ta periexomena tou pinaka sto arxeio 
        printer=0
        for item in inverted_file:
            f.write(f"{printer}: {item}\n")
            printer+=1
    return inverted_file
    
def query_inverted_file(questions, inverted_file,qnum):
    start = time.perf_counter()
    all_results = []
    if qnum>=0:
        lists = []
        for item in questions[qnum]:
            lists.append(inverted_file[item])
        result = merge_intersection(lists)#kanei merge ths listes tou kathe antikeimenou kai sto telos kanei return ola ta transactions pou iparxoun se autes tis listes 
        print("Inverted File result:")
        print(set(result))
    else:    # h idia diadikasia gia ola ta queries 
        for query in questions:
            lists = []
            for item in query:
                lists.append(inverted_file[item])
            result = merge_intersection(lists)
            all_results.append(result)

    end = time.perf_counter()
    print(f"Inverted File computation time = {end - start} seconds")
    return all_results

def questions_inputfile(filename): #bazei se enan pinaka ola ta periexomena tou queries.txt 
    questions=[]
    infile1 = open(filename, "r")
    for line in infile1:
        query=eval(line.strip())
        questions.append(query)
    return questions


if len(sys.argv) != 5:
        print("Usage: python part1.py transactions.txt queries.txt qnum method")
        sys.exit(1)

transactions_txt, queries_txt,qnum,method = sys.argv[1], sys.argv[2],sys.argv[3], sys.argv[4] #pairname orismata 

transactions =do_array(transactions_txt)
questions=questions_inputfile(queries_txt)

qnum=int(qnum) # kanoume akeraio 

if method=="-1":   #an einai -1 ola 
    naive(questions,transactions,qnum)
    sigfile=sigfile_array(transactions) 
    exact_signature_file(questions,sigfile,qnum)  
    bitslice=bitslice_dict(transactions)
    exact_bitslice_signature_file(questions,bitslice,qnum)
    inverted=inverted_file(transactions)
    query_inverted_file(questions,inverted,qnum)
elif method=="0":
    naive(questions,transactions,qnum)  
elif method=="1":
    sigfile=sigfile_array(transactions)  
    exact_signature_file(questions,sigfile,qnum) 
elif method=="2":
    bitslice=bitslice_dict(transactions)
    exact_bitslice_signature_file(questions,bitslice,qnum)
elif method=="3":
    inverted=inverted_file(transactions)
    query_inverted_file(questions,inverted,qnum)
else:
    print("qnum must be -1,0,1,2,3")
