def filter_exam_scores():
    valid_scores=[]
    while True:
        try:
            term=[]
            is_valid=True
            scores=(input("enter your scores or 'exit' to stop the program ")).lower()
            if scores=="exit":
                break
            for score in scores.split():
                item=float(score)
                if item<0 or item>10:
                    print("the scores can't be greater than 10 or less than 0, please try again!")
                    is_valid=False
                    break
                term.append(item)
            if is_valid:
                valid_scores.extend(term)
        except ValueError:
            print("Invalid value: Please, write valid numbers.")
    if len(valid_scores)==0:
        return{
            "status":"empty",
            "count":0
        }
    else:
        return{
            "status":"success",
            "count":len(valid_scores),
            "highest":max(valid_scores),
            "lowest":min(valid_scores),
            "average":round(sum(valid_scores)/len(valid_scores),2)
        }
result=filter_exam_scores()
print(result)