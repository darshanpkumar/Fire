def clean_text(text:str) -> str:
    text1 = text.replace(" ","")
    text1 = text1.lower()
    return text1

def avg_score(num:list[int]) -> float:
    s = 0
    for i in num:
        s += i
    return (s/len(num))

def is_pass(score:int) -> bool:
    if score >= 40:
        return True
    return False

# t:str = "Hello my name is DARSHAN ."
# print(clean_text(t))

# num:list[int] = [1,2,3,4,5]
# print(avg_score(num))

# score:int = 39
# print(is_pass(score))

