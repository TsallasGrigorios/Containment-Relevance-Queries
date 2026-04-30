# Containment-Relevance-Queries

Programm for Containment wueries is part1.py and at cmd you run: part1.py transactions.txt queries.txt qnum method
method=-1 -> naive,exact_signature_file,exact_bitslice_signature_file,query_inverted_file
method=0  -> naive
method=1  -> exact_signature_file
method=2  -> exact_bitslice_signature_file
method =3 -> query_inverted_file
        p
        rint("Usage: python part1.py transactions.txt queries.txt qnum method")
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
