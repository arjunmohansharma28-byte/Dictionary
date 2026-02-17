student_data = {"id1":{"name":"Sarah","class":"V","Subject":'English,Math,Science'},
                "id2":{"name":"David","class":"V","Subject":'English,Math,Science'},
                "id3":{"name":"Sarah","class":"V","Subject":'English,Math,Science'},
                "id4":{"name":"Arjun","class":"V","Subject":'English,Math,Science'},
                }

result= {}
seen = set()
for student_id,details in student_data.items():
    uniquekey = (details["name"],details["class"],details["Subject"])
    if uniquekey not in seen:
        seen.add(uniquekey)
        result[student_id]=details
for k,v in result.items():
    print(k,v)        